# 👩‍🏫 Hinweise für Lehrpersonen

## Idee

Lernende arbeiten mit **eigenen** Daten (Game, Musik, Sport …) statt mit einem vorgegebenen Datensatz. Das steigert die Motivation, ohne dass die Lerninhalte von Modul 141 verloren gehen: Import, Normalisierung, Datentypen, Schlüssel, Abfragen, Zugriffsrechte, Datenschutz und Datensicherheit.

Die Werkstatt erzeugt das bekannte CSV-Format des Datensatzgenerators (14 Spalten, inklusive versteckter Geburtstagsdateien zur Kontrolle der Eigenständigkeit). Bestehende Aufgaben und Musterlösungen bleiben damit gültig.

## Ablauf im Unterricht (Vorschlag)

| Lektion | Inhalt |
|---|---|
| 1 | Installation, Werkstatt 1–3 mit eigenen Daten oder den Beispiel-Rohdaten |
| 2–4 | Schema entwerfen (ERD), Staging-Tabelle, Import, Normalisierung |
| 5–6 | Verbindung, Queries in der Config, Query-Check |
| 7 | Benutzer und Rechte (`GRANT`), Backup und Restore |
| 8 | Gestaltung, Präsentation, Reflexion Datenschutz |

## Kundenaufträge (ab 2.3)

Oben in der Werkstatt wählen die Lernenden den Kundenauftrag. Er legt Benutzer,
Gruppen, uid/gid, Rechte und die Ablage der versteckten Geburtstagsdateien fest, in allen drei Schritten gleich:

| Auftrag | Benutzer (Standard ★) | passt zu |
|---|---|---|
| SurseeData AG – Dateiarchiv (Standard) | admin, traeumer ★, gamer, coder | bisheriger Auftrag, unverändert |
| eSport-Verein – Medienarchiv | vorstand, coach, gamer, media ★ | Fortnite-Rohdaten (DataGrappler) |
| Fussballverein – Saisonarchiv | praesident, kassier, mitglied, gast ★ | Fussball-Rohdaten (DataGrappler) |

Die Wahl wird im Browser gespeichert. Die Prüfung (Schritt 3) meldet, wenn eine CSV zu einem anderen Auftrag
gehört. Neue Aufträge kommen in `web/js/auftraege.js` (der Test `tests/js/auftraege.test.mjs` prüft sie).

## Rohdaten der Lehrperson ergänzen

Lernende können Ihr bisheriges Rohdaten-ZIP in Werkstatt 1 unter «bestehendes Rohdaten-ZIP ergänzen» auswählen. Die Einträge werden **unverändert** (ohne Entpacken) übernommen, die eigenen Dateien kommen unter `<gemeinsamer Ordner>/Files/<benutzer>/<projekt>/` dazu. Pfade wie `/opt/frigg/admin/projekt.txt` bleiben dadurch erhalten.

## Version für Lernende verteilen

Der Ordner `tests/` enthält in `tests/fixtures/schema_sqlite.sql` und `tests/helpers.py` eine **mögliche Lösung** für Schema und Import (SQLite).

- **Installer:** enthält `tests/` nicht. Lernende, die den Installer bekommen, sehen die Lösung nicht.
- **Quellcode als ZIP:** `tests/`, `entwicklung/`, `scripts/`, `.github/` und `CLAUDE.md` sind in `.gitattributes`
  als `export-ignore` markiert. Sie fehlen darum in den Quellcode-ZIPs der Releases und in diesem Archiv:

  ```bash
  git archive --format=zip -o durchblick_lernende.zip main
  ```

  Der Test `tests/test_lernende.py` prüft, dass das so bleibt.
- **Achtung:** Das Repository auf GitHub ist öffentlich. Wer es dort direkt anschaut, findet `tests/` trotzdem.
  Gib Lernenden darum den Installer oder das ZIP, nicht den Link zum Repository.

## Installation auf Schulgeräten

Der Windows-Installer wird bei jedem Push auf `main` automatisch von GitHub Actions gebaut, getestet (Server, Panel, stille Installation und Deinstallation) und als Release veröffentlicht – mit SHA-256-Prüfsumme.

- Installation **pro Benutzer** nach `%LOCALAPPDATA%\Programs\Durchblick`, keine Admin-Rechte nötig.
- Daten der Lernenden in `Dokumente\Durchblick` (Config, `theme/`, `docs/`). Bleiben bei Update und Deinstallation erhalten.
- Stille Verteilung durch die Schul-IT:
  ```
  Durchblick-Setup-2.4.5.exe /VERYSILENT /SUPPRESSMSGBOXES /CURRENTUSER /NORESTART
  ```
  Für alle Benutzer (mit Admin-Rechten): `/ALLUSERS` statt `/CURRENTUSER`.
- Der Installer ist nicht code-signiert. SmartScreen warnt darum beim ersten Mal. Wer das vermeiden will, signiert die EXE mit einem Zertifikat der Schule (`signtool`) oder lässt sie von der Schul-IT freigeben.
- Umgebungsvariable `DURCHBLICK_HOME` setzt einen anderen Datenordner (z.B. ein Netzlaufwerk).

## Automatische Prüfungen

```bash
python3 -m pip install -r requirements-dev.txt
bash scripts/pruefen.sh              # pytest, Node-ZIP-Test, bandit, pip-audit
python3 tests/e2e_browser.py shots   # kompletter Ablauf im Browser, Screenshots in shots/
```

Für den Browser-Test zusätzlich `python3 -m pip install playwright` und `python3 -m playwright install chromium` (oder ein vorhandenes Chrome über `CHROME=/pfad/zu/chrome`).

## Schulserver statt lokal

Durchblick ist für den Betrieb auf dem Rechner der Lernenden gedacht (`127.0.0.1`). Soll es auf einem Server laufen:

- `app: host: 0.0.0.0` und den Servernamen unter `app: erlaubte_hosts:` eintragen.
- **Davor einen Reverse-Proxy mit HTTPS und Anmeldung** setzen – Durchblick selbst hat keine Benutzerverwaltung.
- Pro Person eine eigene Config und einen eigenen DB-Benutzer mit minimalen Rechten verwenden.
