# Projekt auf einem anderen Rechner übernehmen

Diese Anleitung richtet einen Rechner so ein, dass du mit Claude Code an Durchblick
weiterarbeiten kannst. Windows steht im Vordergrund, macOS ist jeweils angegeben.
Zeitbedarf: etwa 20 Minuten.

## Achtung: Geschichte am 2026-12-04 umgeschrieben

Die Git-Geschichte wurde bereinigt (Musterlösung entfernt), `main`, `develop` und alle Tags haben neue
Commit-Nummern. Ein Klon von **vor dem 2026-12-04** darf nicht mehr mit `git pull` aktualisiert werden.
Eigene, noch nicht gepushte Änderungen zuerst sichern, dann den alten Ordner löschen und neu klonen:

```bash
git -C durchblick status          # nichts Ungesichertes mehr?
rm -rf durchblick                 # Windows: Ordner im Explorer löschen
git clone https://github.com/vonam-git/durchblick.git && cd durchblick && git checkout develop
```

Erkennen lässt sich ein alter Klon so: `git log --oneline -1 v2.4.4` zeigt `b76777a` (alt) statt `772c7e6` (neu).

## Kurzfassung für Ubuntu 24.04

Auf einem frischen Ubuntu 24.04 ausprobiert (Python 3.12, Node.js 22): Prüfskript grün,
Server antwortet auf `/api/status`.

```bash
# 1. Programme (python3-tk für das Control Panel)
sudo apt update
sudo apt install -y git curl python3 python3-venv python3-pip python3-tk
sudo snap install node --classic --channel=22   # das Node.js aus apt (18) ist für den ZIP-Test zu alt

# 2. Claude Code (danach Terminal neu öffnen)
curl -fsSL https://claude.ai/install.sh | bash
claude --version

# 3. Repository
git config --global user.name  "Dein Name"
git config --global user.email "deine@adresse.ch"
git clone https://github.com/vonam-git/durchblick.git
cd durchblick
git checkout develop

# 4. Python-Umgebung und Prüfung
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
PYTHON=.venv/bin/python bash scripts/pruefen.sh   # endet mit «Alles geprüft.»

# 5. Claude Code starten und den Startprompt aus Abschnitt 5 einfügen
claude
```

Für `git push` verlangt GitHub einen Token statt des Passworts. Am einfachsten mit
der GitHub-CLI: `sudo apt install -y gh`, dann `gh auth login` (GitHub.com, HTTPS,
im Browser anmelden) und `gh auth setup-git`.

Optional, um mit einer echten Datenbank zu testen: `sudo apt install -y mariadb-server`.
Die automatischen Tests brauchen keine, sie arbeiten mit SQLite.

Die folgenden Abschnitte beschreiben dasselbe ausführlich, auch für Windows und macOS.

## 1. Programme installieren

**Windows** (PowerShell, kein Admin nötig):

```powershell
winget install --id Git.Git -e
winget install --id Python.Python.3.15 -e   # immer die neueste Python-Version nehmen
winget install --id OpenJS.NodeJS.LTS -e    # für die JavaScript-Prüfungen
```

Danach PowerShell schliessen und neu öffnen. Git for Windows bringt auch Git Bash mit;
Claude Code nutzt es für seine Befehle, und das Prüfskript läuft darin.

**macOS:** Python von python.org und Node.js LTS von nodejs.org installieren.
Git ist mit `xcode-select --install` dabei.

## 2. Claude Code installieren und anmelden

```powershell
irm https://claude.ai/install.ps1 | iex          # Windows (PowerShell)
```

```bash
curl -fsSL https://claude.ai/install.sh | bash   # macOS / Linux
```

Prüfen mit `claude --version`. Beim ersten Start von `claude` meldest du dich mit
deinem Claude-Konto an. Anleitung und Systemvoraussetzungen:
https://code.claude.com/docs/en/setup

## 3. Repository holen

```bash
git config --global user.name  "Dein Name"
git config --global user.email "deine@adresse.ch"
git clone https://github.com/vonam-git/durchblick.git
cd durchblick
git checkout develop
```

Beim ersten `git push` fragt Git nach der GitHub-Anmeldung (unter Windows öffnet sich
ein Browserfenster).

## 4. Python-Umgebung einrichten

**Windows** (PowerShell, im Ordner `durchblick`):

```powershell
py -3 -m venv .venv      # neuestes installiertes Python, mindestens 3.11
.venv\Scripts\python -m pip install -r requirements-dev.txt
```

**macOS / Linux:**

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
```

Prüfen, ob alles läuft (unter Windows in **Git Bash**):

```bash
PYTHON=.venv/Scripts/python bash scripts/pruefen.sh   # Windows (Git Bash)
PYTHON=.venv/bin/python bash scripts/pruefen.sh       # macOS / Linux
```

Am Schluss muss «Alles geprüft.» stehen.

## 5. Claude Code starten

Im Ordner `durchblick` `claude` eingeben. Claude Code liest `CLAUDE.md` automatisch.
Für die erste Sitzung diesen Text einfügen:

```text
Ich übernehme das Projekt Durchblick auf diesem Rechner.

1. Lies CLAUDE.md, entwicklung/PROTOKOLL.md und docs/LEHRPERSONEN.md.
2. Prüfe die Umgebung: Branch develop aktuell mit origin? Python-Version,
   .venv vorhanden, Abhängigkeiten aus requirements-dev.txt installiert,
   Node.js vorhanden? Dann scripts/pruefen.sh ausführen (Linux/macOS mit
   PYTHON=.venv/bin/python, Windows mit PYTHON=.venv/Scripts/python in Git Bash).
3. Behebe nur Probleme der Umgebung. Ändere keinen Code und pushe nichts,
   ohne mich zu fragen. Falls das Projekt selbst auf diesem Rechner nicht
   läuft (z.B. Pfade unter Windows), beschreibe das Problem und schlage
   eine Lösung vor.
4. Starte den Server kurz (durchblick_web.py), rufe /api/status ab und
   beende ihn wieder.
5. Fasse in wenigen Sätzen zusammen: Stand des Projekts, offene Punkte aus
   dem Protokoll und dein Vorschlag für den nächsten Schritt.
6. Trag die Sitzung mit /protokoll ins Protokoll ein.
```

## 6. Danach

- Am Ende jeder Sitzung `/protokoll` eingeben.
- Vor einer Sitzung an einem anderen Rechner zuerst `git pull` auf `develop`.
- Arbeit in Chats ausserhalb von Claude Code (z.B. claude.ai) landet nicht von selbst
  im Protokoll. Dort am Schluss eine Zusammenfassung verlangen und in Claude Code mit
  `/protokoll <Zusammenfassung>` eintragen lassen.
