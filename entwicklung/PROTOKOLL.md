# Arbeitsprotokoll Durchblick

Hier wird jede Arbeitssitzung mit Claude (Chat oder Claude Code) festgehalten:
wann, was angefragt wurde, was dabei herauskam und welche Commits entstanden.
Neueste Einträge stehen **unten**. Zeiten in Schweizer Zeit (Europe/Zurich).

Neuen Eintrag anhängen: in Claude Code `/protokoll` eingeben oder die Vorlage
am Ende dieser Datei von Hand kopieren.

> **Commit-Nummern vor dem 2026-12-04:** Die Git-Geschichte wurde am 2026-12-04 umgeschrieben (Musterlösung
> entfernt). Nummern, die sich zuordnen liessen, sind nachgeführt. Ältere Nummern ohne Treffer findest du über
> den Titel: `git log --all --oneline | grep "<Titel>"`. Nummern aus `m141-auftrag` und DataGrappler gelten weiter.

Dieser Ordner (`entwicklung/`) ist nur für Lehrpersonen und die Weiterentwicklung
gedacht. Er gehört nicht in die Version für Lernende (siehe `docs/LEHRPERSONEN.md`).

---

## Offene Punkte

Die offenen Punkte stehen in [`CHECKLISTE.md`](CHECKLISTE.md).

---

## 2026-10-26 10:59 · Erste Version

- **Commit:** `b92ac2f` Erste Version
- **Inhalt:** Grundgerüst Durchblick: Python-Server (FastAPI), Konfiguration
  `durchblick.conf.yml`, Zugriff auf MySQL/MariaDB, PostgreSQL, SQL Server und SQLite.

## 2026-11-10 08:41–14:19 · Werkstatt, Panel, Installer, Kurzclips (Claude Code)

Sitzung: https://claude.ai/code/session_013S26doiEc3g64ozNS8v2bd

**Anfragen**

1. Funktionen aus dem «Datensatzgenerator v1.1» (HTML) als Reiter integrieren:
   CSV generieren und prüfen. Davor Rohdaten (z.B. Fortnite-Skins, Rucksäcke, Tänze)
   einlesen und verkleinern. Daten → CSV → DB → Anzeige im Web. Eigenes CSS für
   Lernende, gutes Look & Feel, Datenschutz, README, Anleitung, Hilfe, Sicherheitschecks.
   Arbeit direkt im Repo mit `develop` und `main`.
2. Control Panel 2.0 ansprechender gestalten.
3. Installer, damit nichts über PowerShell installiert werden muss.
4. Videos und Audio als ca. 5-Sekunden-Clips.

**Ergebnis**

- **Werkstatt** (Reiter mit 3 Schritten): Rohdaten verkleinern (Bilder skaliert,
  EXIF/GPS entfernt, Videos und Audio als 3/5/10-s-Clips, alles im Browser, nichts
  wird hochgeladen), CSV generieren, CSV prüfen (inkl. Warnung vor CSV-Injection).
  Test: 20 MB Rohdaten → ca. 270 KB, CSV mit 0 Fehlern.
- **Web-Oberfläche:** Reiter Start, Übersicht, Browser, Galerie (Bilder, Clips, Audio),
  Tags, Werkstatt, Design (5 Themes + `theme/eigenes.css` für Lernende), Hilfe.
- **Sicherheit:** Host-Prüfung, CSRF-Schutz, strenge CSP, Sicherheits-Header,
  Eingabelimits, Pfadschutz; Prüfskript `scripts/pruefen.sh` (pytest, Node, bandit,
  pip-audit); 32 Tests, E2E-Browsertest.
- **Control Panel** neu gestaltet: Seitenleiste, dunkel/hell, Query-Tester, Protokoll.
- **Windows-Installer** (PyInstaller + Inno Setup, ohne Admin-Rechte), baut sich bei
  jedem Push auf `main` in GitHub Actions; Releases v2.0 und v2.1
  (`Durchblick-Setup-2.1.exe`, ca. 19 MB). Doppelklick-Starter für Windows und macOS.
- **Doku:** README, ANLEITUNG, EIGENES-DESIGN, HILFE, DATENSCHUTZ, LEHRPERSONEN,
  SECURITY, CHANGELOG.

**Commits:** `f162a19`, `136a75e`, `c565071`, `129e692`, `8a23adb`, `f56428a` (Version 2.1)

## 2026-11-10 (nach 14:19) · Anweisung für den Game-Daten-Sammler «gamegrab» (Chat)

Gleiche Sitzung, **ohne Commit** in Durchblick (bewusst getrennt).

**Anfragen**

- Anweisung für ein Tool, das aktuelle Fortnite-Daten (und Daten anderer Spiele)
  herunterlädt und für Durchblick vorbereitet.
- Fragen zu GTA V, Minecraft und FIFA; Minecraft und GTA V aufnehmen, Minecraft vor
  Pokémon, League of Legends streichen; welche Spiele eignen sich für Entitäten und
  Beziehungen? Fussball als Adapter Nr. 3 nach Fortnite und Minecraft.

**Ergebnis**

- Claude-Dokument «Anweisung: Game-Daten-Sammler für Durchblick»:
  https://claude.ai/artifact/RjP3bA4Zo2tHmAnNhj44yQ
  (Ziel, Datenquellen, Entitäten und Beziehungen, Ausgabeformat, Architektur,
  Urheberrecht/Datenschutz, Prompt zum Kopieren, Abnahme, Quellen).
- Reihenfolge der Adapter: 1 Fortnite (Fortnite-API.com), 2 Minecraft
  (PrismarineJS, Texturen nur aus eigener Installation), 3 Fussball (openfootball CC0,
  optional football-data.org und StatsBomb; keine Geburtsdaten, keine echten Logos),
  4 Pokémon (PokéAPI inkl. Schreie), 5 GTA V (nur Fahrzeuge, PEGI 18),
  6 Zelda (optional), 7 Valorant/Magic (Gerüst).
- Fürs ER-Modell am besten: Fussball (alle Muster), Minecraft und Pokémon.
  Fortnite und GTA V sind flach und brauchen eine erfundene Entität (Loadout, Garage).
- Ausgabe in Rohform (mehrwertige Felder mit `|`), `--normalisiert` liefert eine
  Lösung mit Beziehungstabellen und ERD.

## 2026-12-01 18:39 · Protokoll und Übergabe an Claude Code

**Anfrage:** Alle Arbeiten in einer eigenen Datei mit Zeitstempel protokollieren und
das Projekt so vorbereiten, dass mit Claude Code weitergearbeitet werden kann.

**Ergebnis**

- `entwicklung/PROTOKOLL.md` (diese Datei) mit allen bisherigen Sitzungen und offenen Punkten.
- `CLAUDE.md`: Projektüberblick, Befehle, Regeln und Arbeitsablauf für Claude Code.
- Befehl `/protokoll` (`.claude/commands/protokoll.md`) hängt am Ende einer Sitzung
  einen Eintrag an.
- `docs/LEHRPERSONEN.md`: Archiv für Lernende lässt `entwicklung/`, `CLAUDE.md`
  und `.claude/` weg.

## 2026-12-01 20:36 · Anleitung zur Übernahme auf einem anderen Rechner

**Anfrage:** Prompt für Claude Code und Vorbereitung eines anderen Rechners, um das Projekt zu übernehmen.

**Ergebnis**

- `entwicklung/UEBERNAHME.md`: Programme installieren (Git, Python 3.12, Node.js, Claude Code),
  Repo klonen, Python-Umgebung, Prüfskript, Startprompt für die erste Claude-Code-Sitzung.
- Commit der vorherigen Sitzung: `9257f77` Arbeitsprotokoll und Übergabe an Claude Code.

## 2026-12-01 20:40 · Übernahme auf Ubuntu

**Anfrage:** Vorbereitung für einen Rechner mit Ubuntu Linux.

**Ergebnis**

- `entwicklung/UEBERNAHME.md`: Kurzfassung für Ubuntu 24.04 (apt-Pakete inkl. python3-tk,
  Node.js 22 per snap, Claude Code, GitHub-Anmeldung mit `gh`, optional MariaDB).
- Auf frischem Ubuntu 24.04 ausprobiert: Klonen, venv mit Python 3.12, `scripts/pruefen.sh`
  grün (32 Tests), Server antwortet auf `/api/status`.
- Commit der vorherigen Sitzung: `3ee414b` Anleitung zur Übernahme auf einem anderen Rechner.

## 2026-12-01 21:08 · Übernahme auf diesem Rechner (Ubuntu, Python 3.14)

**Anfrage:** Projekt auf diesem Rechner übernehmen: Doku lesen, Umgebung prüfen
(Git, Python, `.venv`, Abhängigkeiten, Node.js), `scripts/pruefen.sh` ausführen,
Server kurz starten und `/api/status` abfragen, Stand und nächsten Schritt zusammenfassen.

**Ergebnis**

- `develop` ist aktuell mit `origin/develop`, Arbeitsverzeichnis sauber.
- Python 3.14.4 (System und `.venv`), Node.js 24.22.3, tkinter vorhanden.
  Alle Pakete aus `requirements-dev.txt` waren schon installiert, nichts geändert.
- `scripts/pruefen.sh` grün: 32 Tests, ZIP-Rundlauf, bandit, pip-audit ohne Befund.
  Einzige Warnung: Starlette meldet, dass `httpx` im TestClient veraltet ist (`httpx2`).
- Server startet, `/api/status` antwortet mit 200 (Version 2.1; keine Verbindung,
  weil auf diesem Rechner kein MySQL läuft, wie erwartet).
- Hinweis: Python 3.14 liegt ausserhalb des offiziell unterstützten Bereichs 3.9–3.13
  (CI prüft nur 3.9 und 3.13), läuft aber.
- Commit der vorherigen Sitzung: `644ea35` Übernahme auf Ubuntu 24.04.

## 2026-12-01 21:38 · Modularer M141-Auftrag (eigenes, privates Repo)

**Anfrage:** Den bisherigen, unübersichtlichen M141-Auftrag (Moodle-Text mit `gna` und `Datensatzgenerator.py`)
neu und modular aufbauen, mit Durchblick als Werkzeug. Kundenauftrag austauschbar, pro Klasse andere Datensätze,
Varianten Dateiwerk (bisher) und Fortnite (DataGrappler), später weitere. Durchblick soll an alle gängigen
Gratis-DBMS anbinden: SQLite, SQL Server, PostgreSQL, MariaDB, MySQL, Oracle, evtl. Firebird und weitere.

**Ergebnis**

- Auftrag bewusst **nicht** in Durchblick (öffentliches Repo; Auftrag enthält Raster, Laborpasswörter,
  Lehrpersonen-Hinweise). Neues privates Repo `vonam-git/m141-auftrag`: Bausteine, Varianten, DBMS-Katalog,
  `bauen.py` erzeugt pro Klasse Auftrag (MD/HTML/PDF) und Lehrpersonen-Dokument, 11 Tests.
- Beide Varianten nutzen das bisherige Kundenmodell (Dateiarchiv), Raster und View `a_check` bleiben gültig.
- DataGrappler bleibt getrennt (Regel «Spieldaten»), Verbindung nur über das Rohdaten-ZIP.
- Gefunden: Durchblick kennt Oracle nur über allgemeines ODBC (ungetestet), Firebird und Db2 gar nicht;
  für MySQL 8 (`caching_sha2_password` ohne TLS) fehlt das Paket `cryptography`.
- Kein Code in Durchblick geändert.

**Commits:** in `m141-auftrag`: `fa1ad18` Modularer M141-Auftrag mit Durchblick

## 2026-12-01 21:57 · Version 2.2: SQL Server, Oracle und Firebird direkt

**Anfrage:** Mit der DBMS-Erweiterung beginnen (Wunsch: alle gängigen Gratis-DBMS), Protokoll-Commits pushen.

**Ergebnis**

- Neue Treiber ohne Systemsoftware: `DBI:MSSQL` (pymssql), `DBI:Oracle` (oracledb Thin, service/sid/Kurzform),
  `DBI:Firebird` (firebirdsql). `cryptography` für MySQL 8.
- Bind-Parameter mit kleinem Tokenizer: `?` in Texten, Bezeichnern und Kommentaren bleibt; Oracle `:1, :2`.
  Oracle/Firebird: Spaltennamen klein, abschliessendes `;` entfernt; SQL Server: `SET TEXTSIZE` (sonst 64 KB).
- Config-Kommentare mit Dialekt-Beispielen; Hinweis: bei SQL Server `offset … fetch next ? rows only`,
  weil Durchblick zuerst das Suchmuster und dann die Anzahl bindet.
- Tests: 20 neue Unit-Tests; `tests/test_dbms_echt.py` prüft die ganze API gegen echte Server
  (lokal mit SQLite grün), CI-Job «datenbanken» mit 6 Containern auf Python 3.9 und 3.13.
- Version 2.2 (APP_VERSION, Inno Setup, CHANGELOG, README, Anleitung). `scripts/pruefen.sh` grün.
- Gepusht: `6b06752`, `b97bb90` auf `develop` und `main` (nur Protokoll, kein Installer-Build).

---

## 2026-12-02 07:03 · CI grün gegen 7 DBMS, Release 2.2

**Anfrage:** `develop` pushen, damit die CI gegen echte Datenbanken prüft; danach Release 2.2 auf `main`
und den Auftrag im Repo `m141-auftrag` pushen (beides freigegeben).

**Ergebnis**

- CI war schon vorher rot: `ubuntu-latest` ist jetzt Ubuntu 26.04, dort fehlt Python 3.9.
  Beide Jobs laufen fest auf `ubuntu-24.04`.
- `firebirdsql` ab 1.4.7 braucht Python 3.10 (ohne `python_requires`): für 3.9 auf `<1.4.7` festgelegt.
  `test_dbms_echt.py` bricht bei Programmierfehlern sofort ab statt 300 s zu warten.
- Ergebnis: «pruefen» 3.9/3.13 grün, «datenbanken» 35/35 auf 3.9 und 3.13 (MariaDB, MySQL, PostgreSQL,
  SQL Server, Oracle, Firebird, SQLite), Installer-Build grün.
- `main` per Fast-Forward nachgezogen (PR #1 «Develop» damit erledigt), Release `v2.2` durch die CI.
- `m141-auftrag`: `260d358` Auftrag auf Durchblick 2.2 gepusht.

**Commits:** `78a5afe` Version 2.2: SQL Server, Oracle und Firebird direkt ·
`c9f72bc` CI: Runner fest auf Ubuntu 24.04 · `3253ca7` Firebird-Treiber auf Python 3.9 festlegen

---

## 2026-12-02 13:18 · Status-Protokoll, DataGrappler Super League, Fussball-Varianten

**Anfragen:** Stand abfragen; globale Status-Regel einrichten (in `entwicklung/`, weil `docs/` an Lernende geht);
DataGrappler prüfen (gamegrab neu bauen oder erweitern?); braucht Durchblick neue Kundendaten?; veraltete Punkte
in m141-auftrag korrigieren und Varianten mit deutschem, spanischem, englischem und Schweizer Fussball; alles pushen.

**Ergebnis**

- `entwicklung/STATUS.md` (jeder Prompt) und `entwicklung/CHECKLISTE.md` (offene Punkte) eingeführt, `CLAUDE.md`
  und `/protokoll` angepasst.
- DataGrappler enthält gamegrab bereits (eigenes Repo, wie verlangt). Neu 1.1.0: Super League über Football.TXT.
- Durchblick braucht keine neuen Kundendaten: Kunden sind Varianten in m141-auftrag, alle mit Modell «dateiarchiv».
  Dort vier Fussball-Varianten ergänzt. Kein Code in Durchblick geändert.

**Commits:** `f9c95a6` Status-Protokoll und Checkliste in entwicklung/ · `7253c60` Status: Push und DataGrappler ·
`9e0f148` Checkliste: gamegrab erledigt … · `73e98da` Status: Frage zu Kundendaten · dieser Protokoll-Commit;
DataGrappler `081a7fe`, m141-auftrag `494a750`

---

## 2026-12-02 13:39 · Version 2.3: Kundenaufträge in der Werkstatt

**Anfrage:** Benutzer und Gruppen pro Kundenauftrag passend machen und die Daten beim Generieren entsprechend
beschreiben; DataGrappler auf aktuelle Ubuntu- und Python-Versionen setzen und prüfen, dass immer das Aktuelle läuft.

**Ergebnis**

- `web/js/auftraege.js`: Dateiwerk (Standard, unverändert), eSport-Verein (vorstand, coach, gamer, media),
  Fussballverein (praesident, kassier, mitglied, gast) mit uid/gid, Rechten, Rollen und eigenen versteckten Pfaden.
  Werkstatt: Auswahl oben + Tabelle; Schritt 1 Benutzerliste, Schritt 2 Besitzer/Rechte/versteckte Pfade, Schritt 3
  gleiche Regeln und Hinweis bei CSV eines anderen Auftrags. `docs/` nennt keine versteckten Pfade (Lösung schützen).
- Tests: `tests/js/auftraege.test.mjs`, `test_web.py`, Browsertest mit zweitem Durchgang «Fussballverein» (lokal grün,
  Chromium aus dem Playwright-Cache über `CHROME=`).
- DataGrappler 1.2.0: CI auf `ubuntu-latest` (26.04) mit Python 3.x + `check-latest` (3.15.2) und 3.10, Abbruch wenn
  nicht neuestes Python, wöchentlich, Dependabot; `gamegrab` nennt den passenden Kundenauftrag. Push-Events lösen dort
  keine Actions-Läufe aus (manuell gestartet: grün) – offen.
- m141-auftrag: `werkstatt.*` pro Variante, Kontrolltext mit den Pfaden der Variante, Test gegen `auftraege.js`.

**Commits:** siehe `git log` (Version 2.3); DataGrappler und m141-auftrag siehe deren `STATUS.md`

---

## 2026-12-02 14:46 · Python nur noch aktuell, Dependabot, Fussball durchgespielt (2.4 – 2.4.2)

**Anfragen:** Keine alten Python-Versionen mehr in keinem Projekt; Dependabot-PRs mergen; Hinweis zu Actions in
DataGrappler; Fussball-Varianten und Fortnite-Variante einmal ganz durchspielen.

**Ergebnis**

- 2.4: Python 3.11 bis neueste (3.15), CI mit 3.11 und 3.x + Prüfung auf neuestes Python, Installer mit 3.15.2.
- 2.4.1: Dependabot-PRs #2–#8 über `develop` übernommen (Release v2.4 bleibt unverändert), künftig `target-branch: develop`.
- DataGrappler: Push-Läufe fehlten, weil Workflows im Actions-Tab freigegeben werden mussten (Nutzer hat bestätigt).
- 2.4.2: Durchspielen aller vier Ligen fand drei Lücken (Autor-Abfrage, `.gitignore` im Archiv, leere CSV), alle behoben.
- 2.4.4: Dependabot-PRs #9–#13 gesammelt übernommen (pyyaml, pyodbc, oracledb, httpx, bandit).
- 2.4.3: Fortnite-Variante durchgespielt; Dateinamen ohne «_» vor der Endung, DataGrappler überspringt «null»-Einträge.

**Commits:** `5907853` Version 2.4 · `3ad0a05` Version 2.4.1 · `8cdc931` Version 2.4.2 · `d587120` Version 2.4.3 · Version 2.4.4 (Dependabot #9–#13, dieser Stand)

---

## 2026-12-04 18:43 · Lösung aus dem öffentlichen Repo, Browser-Test im CI, Anleitung Kursvorbereitung (2.4.5 – 2.4.6)

**Anfragen:** Offene Aufgaben auflisten; Punkt 2 (Playwright im CI) und Punkt 5 (Lösung vor dem Verteilen
entfernen) erledigen; Musterlösung ins private Repo verschieben; Git-Geschichte säubern; Sicherung löschen;
andere Klone; Anleitung für die Lehrperson zur Kursvorbereitung.

**Ergebnis**

- 2.4.5: CI-Job «browser» führt `tests/e2e_browser.py` mit Playwright/Chromium aus (Screenshots als Artefakt).
  `tests/`, `entwicklung/`, `scripts/`, `.github/`, `CLAUDE.md` als `export-ignore`: nicht in `git archive` und Release-ZIPs.
- 2.4.6: Musterlösung (Schemas aller DBMS mit Schlüsseln, Import) nach `m141-auftrag/lehrperson/loesung/`.
  Durchblick testet mit neutralem Schema ohne Schlüssel (ausser Tag/DataTag), `tests/test_lernende.py` wacht darüber.
- Git-Geschichte mit `git filter-repo` bereinigt, Force-Push von `main`, `develop` und allen Tags v2.0–v2.4.6
  (Releases bleiben). Alte Commits hinter PR #1–#13 bleiben per Nummer abrufbar; Entscheid: kein Support-Antrag.
  Sicherung danach gelöscht. Auf diesem Rechner kein weiterer Klon; Hinweis zum Neu-Klonen in `UEBERNAHME.md`.
- m141-auftrag: `VORBEREITUNG.md` (8 Schritte bis zum Kursstart, Kurz-Checkliste), Durchblick-Version 2.4.6,
  Lehrpersonen-Baustein nachgeführt; gepusht (`921113f`, `eb9bd18`).
- Alte Commit-Nummern in diesem Protokoll soweit möglich nachgeführt (Hinweis oben).

**Commits:** `a5a9c23` Version 2.4.5: Browser-Test im CI, Lösung nicht im Archiv · `37a7eed` Version 2.4.6:
Musterlösung aus dem öffentlichen Repo entfernt · `4c41ce4` Übernahme: Hinweis auf umgeschriebene Geschichte ·
dazu Status-Commits (`347d378` bis `2706229`)

---

## 2026-12-07 16:54 · CI repariert, Minecraft, httpx2, Testliste Windows, kantige Bilder (2.5.0 – 2.5.1)

**Anfragen:** Wie es weitergeht (auf Deutsch); Testliste für Windows; Kundenauftrag Minecraft; Wechsel auf `httpx2`;
offene Punkte; m141-auftrag mit Minecraft nachführen und durchspielen; kleine Bilder kantig darstellen; Protokoll
und Übersicht, wo Auftrag, Tests und Material für die Lernenden liegen.

**Ergebnis**

- CI auf `develop` war seit 2026-12-04 rot: `opentelemetry-api` 1.46.0 mit FastAPI 0.165.1 (`TypeError` in
  `get_logger`). Upstream behoben (0.165.2 / 1.46.1), Lauf neu gestartet, grün. Kein eigener Code betroffen.
- 2.5.0: Kundenauftrag «Minecraft-Server – Weltenarchiv» (betreiber, bauteam, spieler, besucher ★) mit Node- und
  Browser-Test; `httpx2` statt `httpx` (keine Starlette-Warnung); `entwicklung/TESTLISTE-WINDOWS.md` zum Abhaken.
  Merge-Commit von PR #14 nach `develop` geholt, damit `main` wieder per Fast-Forward folgt.
- 2.5.1: Bilder bis 128 px in Galerie und Dialog mit `image-rendering: pixelated` (Klasse `pixelig`, per JS
  wegen CSP), im Dialog 256 px breit.
- m141-auftrag: Variante `minecraft` (Blockwerk Langenthal, nur eigenes Material, keine Spieldateien), Beispielklasse
  INP2XD, README und `VORBEREITUNG.md`; Testdaten-Skript `werkzeuge/minecraft_testdaten.py`, `durchspielen.py` mit
  `minecraft`. Ganz durchgespielt: 0 Fehler, 0 Warnungen, Duplikate, versteckte Dateien, Autor, Galerie, Skins kantig.
- Releases v2.5.0 und v2.5.1 durch die CI veröffentlicht.

**Commits:** `e0345ed` Status: CI wieder grün · `7ccd852` Version 2.5.0 · `8185508` Merge origin/main ·
`1260467` Version 2.5.1 · dazu Status-Commits (`9b5ff46`, `a4928a8`, `3873651`, `31cc2e7`).
m141-auftrag: `409540c` Variante Minecraft · `cc9feb7` Minecraft durchgespielt · `918fb0e` Vorbereitung ·
`0f1d0d5` Durchblick 2.5.1

---

## 2026-12-08 12:15 · M141 in deep-check: Werkstatt, Betrieb, echte DBMS, Abgaben ohne Moodle

**Anfragen:** Arbeitsjournal, Projektplan, Reflexionsfragen und Theorietest in deep-check statt in Durchblick oder
Moodle; Zeitplan pro Klasse (Schultag, Ferien, Feiertage); Auftrag direkt im Wiki mit Anleitungen und Bildern.
M141 nach Modulidentifikation V4.0 ergänzen (Backup, Restore, Stored Procedures, Abnahmeprotokoll, Optimierung,
Theorie mit Normen), Datenbankname ohne Geburtsdatum, Oracle aktuell halten. Prüf-Bots über deep-check, alle
offenen Punkte (ohne Plesk). Zum Schluss: alles über deep-check, kein Moodle mehr, Protokolle so nachführen, dass
in jedem Repo weitergearbeitet werden kann.

**Ergebnis**

- In Durchblick selbst kein Code geändert; nur Status-Einträge. Durchblick bleibt das Werkzeug der Lernenden
  (CSV erzeugen, importieren, ansehen).
- deep-check (`~/deep-check`, eigene Sitzung): 2.10.0 (Zeitplan, Projektplan, Arbeitsjournal, Wiki M141),
  2.10.1 (Handlungsziele, Pakete 10–14, Theorie mit Normen), beide mit Prüf-Bots auf `main`. Auf `develop`:
  2.10.2 (Befehle gegen echte DBMS) und 2.11.0 (Datei-Abgaben `art: datei`, Material, Einteilungen für DBMS und
  Abnahmetermine). **Offen dort:** Prüf-Bots über `v2.10.1..develop`, dann Merge und Tag `v2.11.0`; Plesk mit
  `client_max_body_size 48m;`.
- m141-auftrag (`~/m141-auftrag`, privat): Bausteine Betrieb (`lb3.betrieb`), Theorie Betrieb, Testen und Abnahme,
  CI `betrieb.yml` gegen neun DBMS-Images (monatlich), Musterlösung B1, Theorietest LB5 als JSON für deep-check,
  Datenbankname `db_<klasse>_<nummer>`. Moodle abgelöst: Abgaben, Material und Termine über die Werkstatt,
  Dateinamen ohne Namen.
- Wo was weitergeht: deep-check → `docs/Arbeitsprotokoll.md` («Stand»), `docs/CHECKLISTE.md`;
  m141-auftrag → `STATUS.md`, `CHECKLISTE.md`, `entwicklung/PROTOKOLL.md`, `CLAUDE.md` (Zusammenspiel);
  Durchblick → dieser Ordner.

**Commits:** Durchblick: `60317bf`, `0154b15`, `134bfc6`, `c363ecd`, `342df04`, `3548527` (Status) und der Commit
mit diesem Eintrag. deep-check: `20731e8` 2.10.0 · `8ce5166` Prüf-Bots 2.10.0 · `c6f3858` 2.10.1 · `08267b5`
Prüf-Bots 2.10.1 · `6d4f5dc` 2.10.2 · `4bc8a2b` 2.11.0. m141-auftrag: `0bc2bfa`, `5f1fc81`, `e729756`, `f4981e2`,
`c764897`, `bd3bea4`, `f047d0a`, `76361b3`.

---

## 2026-12-22 09:25 · 2.5.2 Kundennamen an verschiedenen Orten

**Anfrage:** Orte der erfundenen Kunden variabel statt immer derselbe Ort (wie in deep-check 2.29.2 und m141-auftrag); Durchblick umbenennen und ausliefern.

**Ergebnis**

- `web/js/auftraege.js`: Standardauftrag «Dateiwerk AG – Dateiarchiv (Standard)», Beispielnamen eSport Club Rheintal, Tippgemeinschaft Anstoss Olten, Blockwerk Langenthal; Kennung `surseedata` bleibt (gespeicherte Auswahl, Tests).
- `docs/LEHRPERSONEN.md`, CHANGELOG, CLAUDE.md (ohne Schulnamen), Protokoll und Status neutral formuliert. Node-Test prüft die Namen.
- Version 2.5.2 (`APP_VERSION`, Installer). `scripts/pruefen.sh` grün (pip-audit lokal nicht möglich, läuft in der CI).

**Commits:** siehe `git log` (2.5.2)

---

<!-- Vorlage für neue Einträge (oberhalb dieser Zeile einfügen):

## JJJJ-MM-TT HH:MM · Kurztitel

Sitzung: <Link, falls vorhanden>

**Anfrage:** …

**Ergebnis**

- …

**Commits:** `abc1234` …

-->
