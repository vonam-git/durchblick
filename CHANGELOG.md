# Änderungen

## 2.5.2 – Kundennamen an verschiedenen Orten

- Werkstatt: Der Standardauftrag heisst «Dateiwerk AG – Dateiarchiv (Standard)»; die Beispielnamen der anderen Aufträge
  nennen verschiedene Orte (eSport Club Rheintal, Tippgemeinschaft Anstoss Olten, Blockwerk Langenthal).
  Benutzer, Rechte und versteckte Pfade sind unverändert; eine gespeicherte Auswahl gilt weiter.

## 2.5.1 – Kleine Bilder kantig

- Galerie und Datensatz-Dialog: Bilder bis 128 × 128 Pixel (z.B. Minecraft-Skins, Icons, Pixel-Art) werden kantig
  statt verschwommen vergrössert (`image-rendering: pixelated`), im Dialog auf 256 Pixel Breite.
- Der Browser-Test prüft, dass nur kleine Bilder so dargestellt werden.

## 2.5.0 – Kundenauftrag «Minecraft-Server»

- Neuer Kundenauftrag «Minecraft-Server – Weltenarchiv» in der Werkstatt: Benutzer `betreiber`, `bauteam`,
  `spieler` und `besucher` ★ mit eigenen Gruppen, Rechten und versteckten Pfaden. Gedacht für eigene Skins,
  Screenshots und Welten der Lernenden.
- Tests: Node-Test für den neuen Auftrag, der Browser-Test prüft die Auswahl aller vier Aufträge.
- Entwicklung: `httpx2` statt `httpx` für den TestClient (Empfehlung von Starlette, keine Warnung mehr).

## 2.4.6 – Keine Musterlösung mehr im Repository

- Die Musterlösung (Schema mit Schlüsseln und Fremdschlüsseln, Import) ist aus dem öffentlichen Repository entfernt.
- Die Tests arbeiten mit einem neutralen Testschema (`tests/fixtures/testschema_sqlite.sql`) ohne Schlüssel;
  Doppelte filtert der Test selbst. Gleiches gilt für die Tests gegen echte Datenbanken.
- `tests/test_lernende.py` prüft zusätzlich, dass kein Testschema Schlüssel enthält.

## 2.4.5 – Browser-Test im CI, Lösung nicht im Archiv

- Der Browser-Test `tests/e2e_browser.py` (Werkstatt 1–3, Import, Galerie, Aufträge) läuft jetzt bei jedem Push
  im CI (Job «browser», Chromium über Playwright). Screenshots liegen als Artefakt bereit.
- `tests/` (Musterlösung), `entwicklung/`, `scripts/`, `.github/` und `CLAUDE.md` sind `export-ignore`: Sie fehlen in
  `git archive` und in den Quellcode-ZIPs der Releases. Neuer Test `tests/test_lernende.py` prüft das.
- `docs/LEHRPERSONEN.md`: kürzerer Archiv-Befehl, Hinweis auf das öffentliche Repository.

## 2.4.4 – Aktuelle Pakete

- Mindestversionen angehoben (Dependabot #9–#13): pyyaml 6.0.4, oracledb 26.2.0, pyodbc 5.5.0,
  für die Entwicklung httpx 0.29.0 und bandit 1.9.4.

## 2.4.3 – Dateinamen ohne «_» vor der Endung

- Werkstatt 1: «Mein Tanz (Turnier).mp4» wird zu `mein_tanz_turnier.mp4` statt `mein_tanz_turnier_.mp4`
  (gefunden beim Durchspielen der Fortnite-Variante mit eigenem Clip).
- Neuer Node-Test `tests/js/dateinamen.test.mjs` für Dateinamen und übersprungene Systemdateien.

## 2.4.2 – Git-Dateien in Rohdaten

- Werkstatt 1 überspringt `.gitignore`, `.gitkeep` und `.gitattributes` wie andere Systemdateien. Sie landeten
  sonst als `gitignore` mit unbekanntem Typ im Archiv (gefunden beim Durchspielen der Fussball-Varianten).

## 2.4.1 – Aktuelle Pakete

- Mindestversionen angehoben (Dependabot): uvicorn 0.55, cryptography 50.0.2, pymysql 1.2.4, psycopg2-binary 2.9.13,
  pymssql 2.4.6, pip-audit 2.10.1; Installer-Build mit `actions/upload-artifact` v7.
- Dependabot schlägt Updates künftig für `develop` vor.

## 2.4 – Nur noch aktuelle Python-Versionen

- Der Windows-Installer enthält immer das **neueste Python** (zurzeit 3.15). Der Build bricht ab, wenn nicht das
  neueste stabile Python verwendet wird.
- Ohne Installer braucht Durchblick **Python 3.11 oder neuer** (3.9 und 3.10 werden nicht mehr gepflegt). Die
  Startskripte melden ein zu altes Python. Unterstützt: 3.11 bis 3.15.
- CI auf dem neuesten Ubuntu mit dem neuesten Python und mit 3.11, auch gegen die echten Datenbanken; wöchentlicher
  Lauf und Dependabot halten Actions und Pakete aktuell. `firebirdsql` ohne Sonderfall für Python 3.9.

## 2.3 – Kundenaufträge in der Werkstatt

- **Kundenauftrag wählen** (oben in der Werkstatt): Er legt Benutzer, Gruppen, uid/gid und Rechte im Archiv fest
  und wo die versteckten Geburtstagsdateien liegen. Neu neben «Dateiwerk AG» (Standard, unverändert):
  «eSport-Verein – Medienarchiv» (vorstand, coach, gamer, media) und «Fussballverein – Saisonarchiv»
  (praesident, kassier, mitglied, gast). Eine Tabelle zeigt pro Benutzer uid, Gruppe, Rechte und Rolle.
- Schritt 1 bietet die Benutzer des Auftrags an, Schritt 2 vergibt Besitzer und Rechte danach, Schritt 3 prüft
  mit denselben Regeln und meldet, wenn die CSV zu einem anderen Auftrag gehört. Die Wahl wird gemerkt.
- Tests: `tests/js/auftraege.test.mjs` (eindeutige uid/gid, Pfade, Standard unverändert), Browsertest mit dem
  Auftrag «Fussballverein».

## 2.2 – Mehr Datenbanken

- **SQL Server direkt** (`DBI:MSSQL:…`, Treiber `pymssql`): kein ODBC-Treiber und keine `odbc.ini` mehr nötig. Lange Texte (`varchar(max)`) werden nicht mehr gekürzt.
- **Oracle direkt** (`DBI:Oracle:service=…;host=…` oder `sid=…`, Kurzform `DBI:Oracle://host:1521/dienst`, Treiber `oracledb` im Thin-Modus): kein Instant Client nötig. CLOB kommt direkt als Text, Spaltennamen werden kleingeschrieben, ein abschliessendes `;` wird entfernt.
- **Firebird** (`DBI:Firebird:database=…;host=…`, Treiber `firebirdsql`, reines Python).
- **MySQL 8:** Anmeldung mit `caching_sha2_password` ohne TLS funktioniert (Paket `cryptography`).
- Bind-Parameter: `?` in Texten (`'…?…'`), Bezeichnern in Anführungszeichen und Kommentaren wird nicht mehr ersetzt. Oracle bekommt `:1, :2, …`.
- `merge …` gilt als schreibende Query und wird im Query-Check nicht ausgeführt.
- Config: Kommentare mit den Unterschieden der DBMS (Zeilen begrenzen, DB-Version, Tags ohne Duplikate, reservierte Wörter).
- Control Panel zeigt die neuen Treiber auf der System-Seite.
- Tests: neuer Test gegen echte Server (MariaDB, MySQL, PostgreSQL, SQL Server, Oracle, Firebird, SQLite) in GitHub Actions mit Containern, inkl. Umlaute, 270-KB-Inhalte und Tags.

## 2.1 – Kurzclips aus Video und Audio

- Werkstatt 1 nimmt aus Videos kleine Clips (3/5/10 s, skaliert, WebM mit Ton) und aus Audio Ausschnitte mit Ein-/Ausblenden (Opus) auf – direkt im Browser, bis zu drei gleichzeitig. Optional Clip + Vorschaubild, Start am Anfang oder in der Mitte. Beispiel-Rohdaten enthalten neu Tanz-Videos und Sounds. Die Galerie spielt Clips beim Darüberfahren ab, der Detaildialog hat einen Player. `/api/raw` unterstützt Range-Anfragen (Safari). Generator kennt neu `.weba`, `.m4a`, `.aac`, `.flac`, `.opus`, `.oga`, `.m4v`, `.ogv`.
- Datenschutz: Auch in Clips werden Metadaten (GPS in Handy-Videos, Song-Tags) entfernt.

## 2.0 – Werkstatt, Galerie und Design

**Neu**
- **Windows-Installer** `Durchblick-Setup-<Version>.exe`: Python und alle Module enthalten, Installation ohne Admin-Rechte, Startmenü- und Desktop-Verknüpfung, deutsch. Wird von GitHub Actions gebaut, getestet und als Release veröffentlicht (mit SHA-256).
- Installierte Version speichert Config, `theme/` und `docs/` in `Dokumente\Durchblick` (`DURCHBLICK_HOME` zum Ändern).
- Doppelklick-Starter `Durchblick-starten.bat` (Windows) und `Durchblick-starten.command` (macOS/Linux) richten beim ersten Start alles selbst ein.
- Programm-Icon.
- **Control Panel neu gestaltet:** Farben wie die Weboberfläche, Hell/Dunkel-Umschalter (wird gemerkt), Seitenleiste statt Reiter (Alt+1 … Alt+6), Startseite mit sechs Schritt-Karten, Status-Anzeige im Kopf, farbige YAML-Hervorhebung im Config-Editor, Zähler für OK/Hinweise/Fehler beim Query-Check, eigener Query-Tester (Doppelklick im Query-Check öffnet die Query dort), übersichtliche System-Seite.
- **Werkstatt** in der Weboberfläche mit drei Schritten:
  1. *Rohdaten vorbereiten:* Ordner, Dateien oder ZIP einlesen; Bilder verkleinern und neu kodieren (WebP/JPEG/PNG, EXIF wird entfernt); Videos und GIFs zu Vorschaubildern; Grössen- und Ordnerlimits; Einsortieren in `Files/<benutzer>/<projekt>/`; bestehendes Rohdaten-ZIP unverändert ergänzen; `_info.json` und `LIESMICH.txt`; fiktive Beispiel-Rohdaten «Game-Shop».
  2. *CSV generieren:* Datensatzgenerator v1.1 integriert (Format unverändert).
  3. *CSV prüfen:* CSV-Prüfung v1.1 integriert, neu mit Warnung bei CSV-Injection.
- **Galerie** mit Ordnerfilter und Bildvorschau im Detaildialog (`gallery.sql_gallery_bind`).
- **Design:** fünf Vorlagen (standard, hell, arcade, terminal, alpen), Live-CSS-Editor, `theme/eigenes.css`, eigene Bilder und Schriften in `theme/`, Abschnitt `ui:` in der Config (Titel, Untertitel, Logo, Fusszeile, Vorlage).
- **Hilfe-Reiter** in der Weboberfläche, Startseite mit Ablauf.
- **Control Panel:** Knöpfe für Werkstatt, Galerie, Design und Hilfe; «Persönliche Kopie anlegen» (`durchblick.conf.local.yml`).
- Passwort optional über `DURCHBLICK_DB_PASS`.
- Dokumentation: Anleitung, Eigenes Design, Hilfe, Datenschutz, Lehrpersonen, Sicherheit.
- Tests (pytest, Node, Browser), `scripts/pruefen.sh`, GitHub Actions.

**Sicherheit**
- Host-Prüfung gegen DNS-Rebinding, CSRF-Schutz für schreibende Anfragen, strenge Content-Security-Policy und weitere Sicherheits-Header, `Cross-Origin-Resource-Policy`, Eingabegrenzen, FastAPI-Doku abgeschaltet, Server-Header entfernt.
- `/api/settag` erwartet jetzt JSON im Body statt Query-Parametern.

**Geändert**
- Weboberfläche aus `durchblick_web.py` nach `web/` ausgelagert.
- Lesende Queries laufen ohne Commit.

## 1.1 – Erste Version

Webserver, Control Panel, Query-Check, Unterstützung für MySQL/MariaDB, PostgreSQL, SQLite und ODBC.
