"""Version für Lernende: Das Archiv aus «git archive» (und die Quellcode-ZIPs der Releases)
enthält weder die Musterlösung in tests/ noch die Entwicklungsdateien (.gitattributes, export-ignore)."""
import shutil
import subprocess  # nosec B404 – nur git mit festen Argumenten, keine Eingaben von aussen
import tarfile
import io
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
GESPERRT = ("tests/", "entwicklung/", "scripts/", ".github/", ".claude/", "CLAUDE.md", "requirements-dev.txt")
LOESUNG = ("CREATE TABLE Usr", "CREATE TABLE Grp", "insert or ignore into Usr")


@pytest.fixture(scope="module")
def archiv():
    git = shutil.which("git")
    if not git or not (ROOT / ".git").exists():
        pytest.skip("kein Git-Checkout")
    # --worktree-attributes: auch noch nicht committete Regeln in .gitattributes gelten
    roh = subprocess.run([git, "archive", "--worktree-attributes", "--format=tar", "HEAD"],  # nosec B603
                         cwd=ROOT, capture_output=True, check=True).stdout
    return tarfile.open(fileobj=io.BytesIO(roh))


def test_archiv_ohne_loesung_und_entwicklung(archiv):
    namen = archiv.getnames()
    falsch = [n for n in namen if n.startswith(GESPERRT)]
    assert not falsch, f"gehört nicht in die Version für Lernende: {falsch[:5]}"
    for noetig in ("durchblick_web.py", "durchblick.conf.yml", "docs/ANLEITUNG.md", "web/index.html",
                   "theme/eigenes.css", "installer/durchblick.spec"):
        assert noetig in namen


def test_keine_loesung_in_verteilten_dateien(archiv):
    for info in archiv.getmembers():
        if info.isfile() and info.name.endswith((".md", ".yml", ".sql", ".js", ".html", ".css", ".py")):
            text = archiv.extractfile(info).read().decode("utf-8", "replace")
            treffer = [s for s in LOESUNG if s.lower() in text.lower()]
            assert not treffer, f"{info.name} enthält Teile der Musterlösung: {treffer}"
