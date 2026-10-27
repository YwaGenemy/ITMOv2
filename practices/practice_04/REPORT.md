# Практика 4 — среда агента, skill и свой MCP

Проект — AI-помощник ревьюера из практики 1 (`POST /api/reviews`). На нём сделана фича A
(валидация входа, US-3) агентом OpenCode 1.19.0, модель `openai/gpt-6.1-sol-fast`, variant medium.

Проверка: `make check` (то же самое, что `sh scripts/check.sh`). Демо MCP: `make mcp-demo`.

## 1. Среда (5 б)

| Что | Файл | Подтверждение применения |
|---|---|---|
| `AGENTS.md` | [AGENTS.md](AGENTS.md) | агент первым делом читает его и style guide — [feature-a-run.txt](evidence/feature-a-run.txt), строки 4–5 |
| skill | [.opencode/skills/test-driven-development](.opencode/skills/test-driven-development/SKILL.md) (готовый, obra/superpowers) | `Skill "test-driven-development"` и чтение `writing-good-tests.md` — там же, строки 14 и 32 |
| MCP | [opencode.json](opencode.json) → `diff-guard` | вызов `diff-guard_inspect_diff` на собственном diff — там же, строка 169 |
| hook | [.opencode/plugins/check-after-edit.js](.opencode/plugins/check-after-edit.js) + runner [scripts/check.sh](scripts/check.sh) | [hook.log](evidence/hook.log): после тестов FAIL (18 failed), после реализации PASS (35 passed); агент видел это в выводе своей правки |

### Зачем такие подключения

- **TDD skill** — фича A это чистая валидация с кучей граничных случаев (20 000 vs 20 001,
  emoji, `null`, пустая строка). Skill заставил сначала зафиксировать их тестами и увидеть RED.
- **diff-guard MCP** — продукт отправляет diff в LLM, и правило SEC-1/API-1 требует сначала
  проверить размер и секреты. Тот же шаг нужен самому агенту перед тем, как показывать или
  ревьюить diff. Tool отдаёт место секрета, но не значение.
- **hook** — агент не может «забыть» прогнать тесты: результат `check.sh` приклеивается к
  выводу каждой правки, FAIL сразу виден в контексте.
- Context7 из презентации подключал, но `mcp.context7.com` из моей сети не открывается
  (обрыв TLS) — убрал, чтобы конфиг не висел с ошибкой.

## 2. Skill (2 б)

Собственный skill [diff-review](.opencode/skills/diff-review/SKILL.md): ревью diff в формате
продукта OUT-1 (≤ 3 риска с file/line/evidence) + скрипт
[validate_review.py](.opencode/skills/diff-review/scripts/validate_review.py), который механически
проверяет схему, лимит рисков и что `evidence` реально есть в указанной строке новой версии
файла. Скрипт покрыт тестами ([test_validate_review.py](tests/test_validate_review.py)).

Запуск: [diff-review-run.txt](evidence/diff-review-run.txt) — skill загружен, diff проверен через
`inspect_diff`, результат [review.json](evidence/review.json), валидатор `OK`.

Разбор готового TDD skill своими словами: это не код, а жёсткая процедура red-green-refactor,
которая запрещает писать реализацию до падающего теста. Отдельный файл `writing-good-tests.md`
объясняет, какие тесты считать хорошими — проверять поведение, а не моки. Агент реально
следовал ему: сначала 18 падений, потом минимальная реализация. Минус — тестов получилось
больше, чем надо (35 штук, uuid4 проверяется в каждом).

## 3. Свой MCP (2 б)

[mcp_server/diff_guard.py](mcp_server/diff_guard.py) (логика — [diffscan.py](mcp_server/diffscan.py)),
tool `inspect_diff(diff)` → размер, файлы, найденные секреты (вид/файл/строка) и `redacted_diff`.

- Реальный вызов агентом — [feature-a-run.txt](evidence/feature-a-run.txt) и
  [diff-review-run.txt](evidence/diff-review-run.txt).
- Успех и ошибочный вход через MCP-клиент по stdio — [mcp-demo.txt](evidence/mcp-demo.txt):
  diff с ключом → `secrets` с местом, пустой → `invalid_request`, текст → `not_a_diff`,
  20 021 символ → `diff_too_large`, во всех ошибках `isError=True`.

## 4. Рефлексия (1 б)

[reflection.md](reflection.md)
