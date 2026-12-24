# HANDOFF

## Состояние

- Фича A (US-3, валидация входа) реализована: `app/review.py`, тесты `tests/test_validation.py`.
- Среда: `AGENTS.md`, skills `test-driven-development` и `diff-review`, MCP `diff-guard`,
  hook `check-after-edit` → `sh scripts/check.sh`.
- `sh scripts/check.sh`: 35 passed.

## Дальше по бэклогу

- US-4 (фича B): deadline LLM → 504 `llm_timeout`, исключение адаптера → 502 `llm_failed`.
  Параметр `deadline_s` в `handle_review` уже есть, но не используется.
- US-2: очистка секретов перед вызовом LLM. Логику можно взять из `mcp_server/diffscan.py`.
- US-1: проверка схемы ответа модели (`invalid_llm_output`, ≤ 3 риска).

## Ограничения

- OpenCode 1.19.0: hooks в формате `tool.execute.after`, не 2.x.
- Context7 из этой сети недоступен.
- Агент в `opencode run` не может читать вне проекта (`/tmp` автоотклоняется).
