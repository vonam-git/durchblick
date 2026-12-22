# CLAUDE.md – Hinweise für Claude Code

Durchblick ist ein Lern-Tool für **Modul 141 «Datenbanksysteme in Betrieb nehmen»**
(Berufsfachschule, Informatiker/in Plattformentwicklung EFZ, ICT-Fachfrau/-mann EFZ).
Lernende erzeugen aus Rohdaten eine CSV, importieren sie in ihre Datenbank und sehen
das Ergebnis in einer Weboberfläche, die sie mit eigenem CSS gestalten.

## Zuerst lesen

> **Zusammenspiel:** Der M141-Auftrag liegt privat in `~/m141-auftrag` (Stand: `STATUS.md`, `CHECKLISTE.md`).
> Werkstatt, Wiki `/m141`, Abgaben, Material, Termine und LB5 laufen in deep-check (`~/deep-check`, Stand:
> `docs/Arbeitsprotokoll.md` und `docs/CHECKLISTE.md`), nicht in Moodle und nicht in Durchblick.

1. `entwicklung/PROTOKOLL.md` (Sitzungen), `entwicklung/STATUS.md` (jeder Prompt, neueste oben) und
   `entwicklung/CHECKLISTE.md` (offene Punkte)
2. `README.md` und `docs/LEHRPERSONEN.md`: Überblick, Installation, Verteilung an Lernende
3. `CHANGELOG.md`: Versionen
4. `entwicklung/UEBERNAHME.md`: Einrichtung auf einem neuen Rechner

## Protokoll führen (Pflicht)

Am Ende jeder Sitzung, in der etwas geändert oder entschieden wurde, einen Eintrag in
`entwicklung/PROTOKOLL.md` anhängen (Befehl `/protokoll`). Den Eintrag unten anfügen,
vor der Vorlage. Er enthält:

- Datum und Uhrzeit in Schweizer Zeit (`TZ=Europe/Zurich date '+%Y-%m-%d %H:%M'`) und einen Kurztitel
- den Link zur Sitzung, falls einer vorhanden ist
- die Anfragen in eigenen Worten
- das Ergebnis zusammengefasst, nicht jeden Schritt
- die Commits (Kurz-Hash und Titel)

Erledigte offene Punkte in `entwicklung/CHECKLISTE.md` abhaken, neue ergänzen. Jeden Prompt zusätzlich
in `entwicklung/STATUS.md` festhalten (neueste oben); nicht in `docs/`, das geht an die Lernenden. Das Protokoll mit der Arbeit zusammen committen.

## Aufbau

| Datei / Ordner | Inhalt |
|---|---|
| `durchblick_web.py` | FastAPI-Server, API, Sicherheits-Middleware, `APP_VERSION` |
| `durchblick_db.py` | Konfiguration, DB-Treiber (MariaDB/MySQL, PostgreSQL, SQL Server, Oracle, Firebird, SQLite, ODBC), Datenordner |
| `durchblick_panel.py` | Control Panel (Tkinter): Start/Stopp, Konfiguration, Prüfen, Query-Tester |
| `durchblick.conf.yml` | Standard-Konfiguration mit allen SQL-Abfragen; lokale Kopie `durchblick.conf.local.yml` |
| `web/` | Oberfläche: `index.html`, `css/app.css`, `themes/`, `js/` (app, auftraege, generator, checker, compressor, zipwriter) |
| `theme/eigenes.css` | Vorlage für das eigene Design der Lernenden |
| `docs/` | Doku für Lernende; wird in den Installer gepackt und in den Datenordner kopiert |
| `tests/` | pytest, Node-ZIP-Test, E2E (Playwright), `test_dbms_echt.py` gegen echte DBMS (CI-Container); neutrales Testschema `fixtures/testschema_sqlite.sql`, **keine** Lösung |
| `installer/` | PyInstaller-Spec, Inno-Setup-Skript, Icon |
| `.github/workflows/` | `pruefen.yml` (Tests), `installer.yml` (Windows-Installer, Release bei Push auf `main`) |
| `entwicklung/` | Arbeitsprotokoll, nur für die Weiterentwicklung |

## Befehle

```bash
python3 -m venv .venv && . .venv/bin/activate
python3 -m pip install -r requirements-dev.txt
python3 durchblick_web.py          # Server auf http://127.0.0.1:3000
python3 durchblick_panel.py        # Control Panel
bash scripts/pruefen.sh            # alle Prüfungen: Syntax, pytest, Node, bandit, pip-audit
python3 tests/e2e_browser.py shots # optional, braucht Playwright + Chrome
```

Vor jedem Commit muss `bash scripts/pruefen.sh` grün sein.

## Git und Releases

- Gearbeitet wird auf `develop`. Wenn alles grün ist, `main` per Fast-Forward nachziehen und beide pushen.
- Ein Push auf `main` baut den Installer und veröffentlicht das Release `v<APP_VERSION>`.
  Für eine neue Version: `APP_VERSION` in `durchblick_web.py`, `#define` in
  `installer/durchblick.iss` und `CHANGELOG.md` anpassen.
- Änderungen nur an `*.md` oder `docs/**` lösen keinen Installer-Build aus.
- Tags nicht selbst pushen, das macht die CI.
- Commit-Nachrichten auf Deutsch: Titel plus kurze Aufzählung.

## Regeln

- **Sprache:** Schweizer Hochdeutsch (ss statt ß). Lernende werden mit «du» angesprochen.
  Doku kurz, klar und ohne Fachjargon, wo er nicht nötig ist.
- **Datenschutz:** Die Werkstatt arbeitet nur im Browser, es wird nichts hochgeladen.
  Die Weboberfläche lädt nichts von externen Servern (CSP `script-src 'self'`, keine CDNs,
  keine Webfonts von aussen). CSV-, ZIP- und Rohdaten-Dateien kommen nie ins Repo (`.gitignore`).
- **Sicherheit:** Host-Prüfung, CSRF-Header `X-Durchblick: 1` + Origin bei POST,
  Sicherheits-Header, Eingabelimits und Pfadschutz beibehalten. Neue Endpunkte brauchen
  Tests in `tests/test_web.py`. bandit-Meldungen nicht nur mit `# nosec` stummschalten,
  sondern begründen.
- **Lösung schützen:** Das Repo ist öffentlich. Die Musterlösung (Schema mit Schlüsseln, Import) liegt seit 2.4.6
  im privaten Repo `~/m141-auftrag`, Ordner `lehrperson/loesung/`. Testschemas in `tests/` bleiben ohne
  Schlüssel und Fremdschlüssel (ausser Tag/DataTag, `tests/test_lernende.py` prüft das).
  Lösungen nie in `tests/`, `docs/`, `web/` oder in die Standard-Konfiguration schreiben.
- **Spieldaten:** Der Game-Daten-Sammler «gamegrab» gehört in ein **eigenes Repository**.
  In Durchblick kommt weder Code, der fremde Spieleinhalte herunterlädt, noch Material
  von Spielefirmen. Die Anweisung dazu ist im Claude-Dokument
  https://claude.ai/artifact/RjP3bA4Zo2tHmAnNhj44yQ, die Zusammenfassung im Protokoll.
- **Kompatibilität:** nur gepflegte Python-Versionen: ab 3.11 bis zur neuesten (CI prüft 3.11 und immer das neueste Python, der Installer enthält das neueste). Keine alten Python-Versionen mehr verwenden. Windows, macOS und Linux. Pfade mit `pathlib`, Dateien als UTF-8.
