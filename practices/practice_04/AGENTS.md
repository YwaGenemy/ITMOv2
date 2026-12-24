# практика 4

<!-- Учебный сервис `POST /api/reviews`: принимает diff одного PR и возвращает проверяемые замечания. -->

учебный сервис принимает `diff` одного PR, и возращает значение которое проверяем (4xx);

## где, че, да, как

- `docs/requirements.md` - спека, что надо.
- `docs/style-guide.md`- поведение работы.
- Код: `app/review.py` (логика), `app/llm.py` (адаптер и `FakeLLM`), `app/server.py` (HTTP).
- Пример теста: `tests/test_example.py`.
- Собственный MCP: `mcp_server/diff_guard.py`, tool `inspect_diff`.
- `docs/HANDOFF.md` - хендофф для второго агента ревьювера.

## проверка

- команда проверки - `sh scripts/check.sh`
- после правки хук `.opencode/pluigins/check-after-edit.js`,сам запускает `sh` и добавляет результат к выводу инструмента. FAIL - фиксим.

## Процесс ворки ворки

- работаем в формате `TDD` (реализация от тестов);
- перед отправкой diff в любую модель или отчет проверяем `inspect_diff`. (MCP `diff-guard`) - размер и секреты. 
- сам ревью выполняет `diffscan.py`, skill - `diff-review`.


