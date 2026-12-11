import json
import subprocess
import sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[1]
LESSONS = json.loads((ROOT / 'curriculum/lessons.json').read_text())

def test_curriculum():
    assert [x['day'] for x in LESSONS] == list(range(1, 31))
    for lesson in LESSONS:
        assert lesson['correct'] in lesson['options']
        assert len(set(lesson['options'])) == 2
        assert lesson['exercise'] and lesson['concept']

@pytest.mark.parametrize('lesson', LESSONS, ids=lambda x: str(x['day']))
def test_example(lesson, tmp_path):
    script = ROOT / 'python' / f"day{lesson['day']:02}.py"
    assert script.read_text().strip() == lesson['code'].strip()
    result = subprocess.run([sys.executable, str(script)], cwd=tmp_path, capture_output=True, text=True, timeout=5)
    assert result.returncode == 0, result.stderr
