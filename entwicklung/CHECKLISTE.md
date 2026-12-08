# Checkliste Durchblick

Offene und erledigte Punkte. Erledigtes mit `[x]` abhaken und nach unten verschieben.

## Offen

- [ ] Kundenaufträge: weitere Aufträge (z.B. Pokémon) bei Bedarf in `web/js/auftraege.js`
- [ ] Control Panel auf echtem Windows testen: Liste in `TESTLISTE-WINDOWS.md` durchgehen
- [ ] Control Panel auf echtem macOS testen (bisher nur Linux/Xvfb und Windows-CI)
- [ ] DataGrappler: Valorant-Adapter umsetzen (bisher nur Gerüst)
- [ ] Db2: Anbindung prüfen (`ibm_db` ist gross, bis dahin über ODBC)
- [ ] Auftrag liegt im privaten Repo `vonam-git/m141-auftrag`, nicht hier

## Erledigt

- [x] M141 ohne Moodle: Abgaben, Material und Termine in deep-check (2.11.0); Durchblick-Doku nennt keine Lernplattform, nichts zu ändern (2026-12-08)
- [x] Kundenauftrag «Minecraft-Server – Weltenarchiv» (2.5.0)
- [x] TestClient auf `httpx2` umgestellt, keine Warnung mehr (2.5.0)
- [x] Testliste für Windows geschrieben (`TESTLISTE-WINDOWS.md`, 2026-12-07)
- [x] Andere Klone: auf diesem Rechner keine weiteren; Anleitung zum Neu-Klonen in `UEBERNAHME.md` (2026-12-04)
- [x] Sicherung vor der Bereinigung gelöscht (2026-12-04)
- [x] Entschieden 2026-12-04: alte Commits hinter PR #1–#13 bleiben auf GitHub (kein Support-Antrag)
- [x] Git-Geschichte bereinigt (filter-repo, Force-Push Branches und Tags, 2026-12-04)
- [x] Musterlösung ins private `m141-auftrag` (`lehrperson/loesung/`) verschoben, Tests mit neutralem Schema (2.4.6)
- [x] Browser-Test (`e2e_browser.py`, Playwright) läuft im CI als Job «browser»
- [x] Lösung in `tests/` aus Lernenden-Archiv und Release-ZIPs ausgeschlossen (`export-ignore`, Test `test_lernende.py`)
- [x] Dependabot-PRs #9–#13 als Version 2.4.4 übernommen
- [x] Dependabot-PRs #2–#8 als Version 2.4.1 übernommen; künftige PRs auf develop
- [x] Version 2.4: nur gepflegte Python-Versionen (3.11 bis neueste), CI und Installer mit neuestem Python
- [x] Version 2.3: Kundenaufträge in der Werkstatt (Benutzer, Gruppen, Rechte, versteckte Pfade pro Auftrag)
- [x] DataGrappler 1.1: Super League (`ch.1`, `ch.2`) über Football.TXT; m141-auftrag: vier Fussball-Varianten
- [x] «gamegrab» im eigenen Repo `vonam-git/DataGrappler` (6 Adapter, 61 Tests grün, Stand 2026-11-10)
- [x] Geprüft: openfootball hat die Super League, aber nur als TXT (siehe oben)
- [x] Weitere DBMS anbinden: SQL Server direkt (`pymssql`), Oracle direkt (`oracledb`), Firebird (`firebirdsql`) – Version 2.2
- [x] CI-Lauf «datenbanken» (echte Server in Containern) abwarten und Fehler beheben, danach Release 2.2
- [x] m141-auftrag: DBMS-Katalog und Anhänge auf Durchblick 2.2 nachführen (SQL Server/Oracle ohne ODBC, Firebird «ja»)
- [x] MySQL 8: `cryptography` in `requirements.txt` aufnehmen (`caching_sha2_password` ohne TLS)
- [x] CI: echte DB-Tests mit Service-Containern (MariaDB, MySQL, PostgreSQL, SQL Server, Oracle Free, Firebird)
