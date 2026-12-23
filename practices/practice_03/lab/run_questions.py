"""Run each QUESTIONS.md prompt in a fresh local OpenCode session."""
import json
import os
import re
import shlex
import shutil
import subprocess
import tempfile
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    source = (ROOT / 'QUESTIONS.md').read_text(encoding='utf-8')
    questions = re.findall(r'^\d+\. (.+)$', source, re.MULTILINE)
    if len(questions) != 5:
        raise SystemExit('Ожидалось 5 вопросов в QUESTIONS.md')
    output = ROOT / 'results' / datetime.now().strftime('%Y%m%d-%H%M%S')
    output.mkdir(parents=True)
    print(output, flush=True)
    sessions = set()
    with tempfile.TemporaryDirectory() as work:
        # Keep the report, questions and previous answers outside the agent workspace.
        for name in ('Makefile', 'README.md', 'service.py', 'test_service.py',
                     'repo-system.txt', 'opencode.json'):
            shutil.copyfile(ROOT / 'demo' / name, Path(work) / name)
        for i, question in enumerate(questions, 1):
            print(f'[{i}/5] {question}', flush=True)
            start = time.monotonic()
            result = subprocess.run(
                ['opencode', 'run', '--dir', work, '--agent', 'local-guide', '--model',
                 'lmstudio/qwen3.5-4b', '--format', 'json', question],
                cwd=work, env={**os.environ, 'PWD': work},
                stdout=subprocess.PIPE, text=True, timeout=600,
                stdin=subprocess.DEVNULL,
            )
            events = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
            ids = {e['sessionID'] for e in events if e.get('sessionID')}
            answer = '\n'.join(e['part']['text'] for e in events if e['type'] == 'text')
            record = dict(question=question, answer=answer, seconds=round(time.monotonic()-start, 2),
                          sessions=sorted(ids), tools=[e['part']['tool'] for e in events if e['type'] == 'tool_use'],
                          errors=[e for e in events if e['type'] == 'error'])
            (output / f'{i}.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
            if result.returncode or record['errors'] or not answer.strip() or len(ids) != 1 or ids & sessions:
                raise SystemExit(f'Проверь результат: {output}/{i}.json')
            sessions.update(ids)
            print(f"{answer}\n({record['seconds']} с)", flush=True)
            command = shlex.join(['opencode', str(ROOT / 'demo'), '-s', record['sessions'][0]])
            print(f'Открыть сессию: {command}\n', flush=True)


if __name__ == '__main__':
    main()
