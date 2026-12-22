# Status Durchblick

Jeder Prompt an Claude mit kurzer Zusammenfassung, **neueste oben**.
Offene Punkte stehen in [`CHECKLISTE.md`](CHECKLISTE.md), Sitzungen ausführlich in [`PROTOKOLL.md`](PROTOKOLL.md).
Dieser Ordner gehört nicht in die Version für Lernende.

---

## 2026-12-22 09:25 CET

**Prompt:** «ja, durchblick umbenennen und ausliefern»

**Zusammenfassung:** 2.5.2: Kundennamen an verschiedenen Orten (Dateiwerk AG statt bisheriger Name), Kennung unverändert; danach `main` nachgezogen, Installer baut die CI. Im privaten Repo `m141-auftrag` den Auftragstitel nachführen.

## 2026-12-08 12:25 CET

**Prompt:** «prüf bots und merge mache ich im anderen claude, aktuell sit es gut, ich prüfe mal danke»

**Zusammenfassung:** Prüf-Bots und Merge von deep-check 2.11.0 macht Mark in der deep-check-Sitzung (vermerkt in `~/deep-check/docs/Arbeitsprotokoll.md`). Nichts geändert.

## 2026-12-08 12:15 CET

**Prompt:** «bitte offene punkte anpassen bitte auch in der doku alles so anpassne, neu wird alles über deep-check laufen, moodle braucht es nicht mehr, dann die protokolierung der sitzung bitte nachziehen, dass ich egal in welchem claude code im repo weiterarbeiten kann»

**Zusammenfassung:** deep-check 2.11.0 auf `develop` (Datei-Abgaben, Material, Einteilungen für DBMS und Abnahmetermine; Wiki M141 mit Abgaben LB1/LB3/LB4); in `~/m141-auftrag` Moodle abgelöst. Protokoll der ganzen Sitzung in `PROTOKOLL.md`, Querverweise in `CLAUDE.md` aller drei Repos. In Durchblick kein Code geändert. Offen in deep-check: Prüf-Bots, Merge, Plesk.

## 2026-12-08 09:34 CET

**Prompt:** «mache alle offenen punkte, plesk mache ich selbst, beachte, deepcheck mache ich normalerweise in einem ander claude code, d..h bitte dort alles vermerken, dass ich dann am ursprünglichen ort noch andere dinge erweitern kann, ist das bereits so»

**Zusammenfassung:** In `~/m141-auftrag`: CI gegen echte DBMS (Backup, Restore, Prozeduren, Musterlösung B1), Theorietest LB5, PostgreSQL 19. deep-check 2.10.2 auf `develop` mit Übergabe in `CLAUDE.md` und Arbeitsprotokoll (Prüf-Bots dort offen). In Durchblick nichts geändert.

## 2026-12-08 09:10 CET

**Prompt:** «ja gerne» (Prüf-Bots über deep-check 2.10.1, dann Merge nach `main`)

**Zusammenfassung:** Fünf Bots, Befunde in deep-check und `~/m141-auftrag` behoben; deep-check `main` und Tag `v2.10.1`. In Durchblick nichts geändert.

## 2026-12-08 08:57 CET

**Prompt:** «https://www.modulbaukasten.ch/Module/141_4_Datenbanksystem%20in%20Betrieb%20nehmen.pdf gerne kannst du im auftrag zu den offenen themen, Backup, Restore, stored Procedures abnahmeprotokoll und optimierung noch ergänzen …»

**Zusammenfassung:** Arbeit in `~/m141-auftrag` (Bausteine Betrieb, Theorie mit Normen, Datenbankname ohne Geburtsdatum, Oracle 26ai, Versionsprüfung) und deep-check 2.10.1 auf `develop`. In Durchblick nichts geändert.

## 2026-12-08 08:19 CET

**Prompt:** «ja gerne» (Prüf-Bots in deep-check, dann Merge)

**Zusammenfassung:** Arbeit in deep-check (2.10.0 auf `main`, Tag `v2.10.0`) und `~/m141-auftrag`. In Durchblick nichts geändert.

## 2026-12-08 06:44 CET

**Prompt:** «ja gerne, dann auch bedenken, dass zeitplan, eine klasse hat am dienstag schule, eine andere am Mittwoch, mal ist ein feiertag, mal sind ferien etc. dann ki erkennung kannst du weglassen, dann könntest du ja den auftrag grad direkt dort einbinden und alles vorbereiten, auch mit printscreens und anleitungen, dann auch mit verlinkungen zu den downlownloads zum arbeitsjorunal und allem, wäre das eine gute idee»

**Zusammenfassung:** Arbeit in deep-check (2.10.0 auf `develop`: Zeitplan, Projektplan, Arbeitsjournal, Wiki M141)
und in `~/m141-auftrag`. Bildschirmfotos von Durchblick (E2E, erfundene Daten) im Wiki M141. In Durchblick nichts geändert.

## 2026-12-07 22:21 CET

**Prompt:** «irgendwie soll Arbeitsjournal eingebunden werden, prüfe ob https://github.com/vonam-git/Deep-Check.git eine möglichkeit wär, das arbeitsjournal dort zu führen […] passt das in deep-check oder soll dass irgendwie anders eingebaut werden, der Theorietest kann auch direkt hier drin sein, vielleicht auch reflexionsfragen zu den arbeitspaketen»

**Zusammenfassung:** Deep-Check (2.9.10) und `m141-auftrag` (LB2 Arbeitsjournal, LB5 Theorieprüfung) geprüft.
Empfehlung: Arbeitsjournal, Reflexionsfragen, Projektplan mit Meilensteinen und Theorietest gehören in Deep-Check
(Werkstatt mit Nachweisen `text`/`reflexion`, Mindestwörter, Stichworte, Ähnlichkeitshinweis, PDF pro Nummer, SEB-Prüfungen
schon vorhanden; M141 in `lib/module.js` eingetragen). Neu nötig dort: Wiki `wiki/m141`, Soll-/Ist-Datum pro Posten,
Journal-Einträge mit Zeitstempel, Übersicht Nummer × Meilenstein. Keine automatische KI-Erkennung als Urteil, nur Hinweise.
Durchblick bleibt unverändert (lokal, ohne Konten).

## 2026-12-07 17:02 CET

**Prompt:** «für heute ok»

**Zusammenfassung:** Sitzung beendet. Stand: `main` und `develop` auf 2.5.1 (Release `v2.5.1`), m141-auftrag gepusht.
Offen laut `CHECKLISTE.md`: Windows-Test nach `TESTLISTE-WINDOWS.md`, macOS-Test, weitere Aufträge, Db2, Valorant-Adapter.

## 2026-12-07 16:54 CET

**Prompt:** «in protokoll schreiben und mir zeigen, wo ich auftrag und alles sehen kann wie ich testen muss, was ich den lernenden zeigen muss»

**Zusammenfassung:** Protokolleintrag in `PROTOKOLL.md` (und in m141-auftrag). Minecraft-Auftrag INP2XD als PDF gebaut.
Übersicht im Chat: wo Auftrag, Lehrpersonen-Dokument, Testlisten und Material für die Lernenden liegen.

## 2026-12-07 14:23 CET

**Prompt:** «ja, pixelated für kleine bilder machen»

**Zusammenfassung:** Version 2.5.1. `web/js/app.js` setzt nach dem Laden die Klasse `pixelig` auf Bilder bis
128 × 128 px (Galerie und Datensatz-Dialog, ohne Inline-Handler wegen CSP), `web/css/app.css` stellt sie mit
`image-rendering: pixelated` dar, im Dialog 256 px breit. Browser-Test prüft die Klasse; Minecraft-Durchspielen:
genau die drei 64×64-Skins kantig (Skript in `m141-auftrag` erfasst das jetzt).

## 2026-12-07 14:19 CET

**Prompt:** «ja, durchspielen»

**Zusammenfassung:** Minecraft-Variante mit Durchblick 2.5.0 ganz durchgespielt (Skript im privaten `m141-auftrag`,
Platzhalter-Testdaten ohne Spieldaten): CSV gültig, 0 Fehler, 0 Warnungen, Duplikate erkannt, versteckte Dateien
und Autor korrekt, Galerie 11 Bilder, keine Konsolenfehler. In Durchblick nichts geändert.

## 2026-12-07 14:14 CET

**Prompt:** «ja, m141-auftrag nachführen mit minecraft»

**Zusammenfassung:** Im privaten Repo `m141-auftrag` Variante `minecraft` (Blockwerk Langenthal, eigenes Material, keine
Spieldateien) mit Beispielklasse, README, `VORBEREITUNG.md` und Durchblick-Version 2.5.0 ergänzt, gepusht.
Werte mit `web/js/auftraege.js` abgeglichen. Durchblick selbst unverändert.

## 2026-12-07 13:00 CET

**Prompt:** «was ist offen»

**Zusammenfassung:** Offene Punkte aus `CHECKLISTE.md` aufgelistet, dazu der fehlende Protokolleintrag der Sitzung.

## 2026-12-07 12:43 CET

**Prompt:** «mach bitte testliste für windows umgebung, punkt 2 gerne mit minecraft und dann punkt 5 wechseln auf httpx2»

**Zusammenfassung:** Version 2.5.0. `entwicklung/TESTLISTE-WINDOWS.md` (Installation, Panel, Server, Werkstatt,
Datenbank, Design, Update/Deinstallation zum Abhaken). Neuer Kundenauftrag «Minecraft-Server – Weltenarchiv»
(betreiber, bauteam, spieler, besucher ★) mit Node- und Browser-Test, Tabelle in `docs/LEHRPERSONEN.md`.
`requirements-dev.txt`: `httpx2` statt `httpx`, pytest ohne Warnung. Merge-Commit von PR #14 aus `main` in `develop`
geholt, damit `main` wieder per Fast-Forward folgt.

## 2026-12-07 12:36 CET

**Prompt:** «bitte deutsch»

**Zusammenfassung:** Antwort zum Stand (CI wieder grün, offene Punkte) auf Deutsch wiederholt.

## 2026-12-07 12:28 CET

**Prompt:** «wie gehet es weiter»

**Zusammenfassung:** Stand geprüft. Der letzte CI-Lauf auf `develop` (2026-12-04) war rot: `opentelemetry-api` 1.46.0
vertrug sich nicht mit FastAPI 0.165.1 (`TypeError` in `get_logger`, alle API-Tests). Kein Fehler im eigenen Code;
mit FastAPI 0.165.2 und opentelemetry-api 1.46.1 lokal alles grün, CI-Lauf neu gestartet: alle Jobs grün.
Nächste Schritte siehe `CHECKLISTE.md` (Control Panel auf Windows/macOS testen, Valorant-Adapter, weitere Aufträge, Db2).

## 2026-12-04 18:44 CET

**Prompt:** «für heute ok»

**Zusammenfassung:** Sitzung beendet. Protokolleintrag geschrieben, alte Commit-Nummern im Protokoll nach dem
Umschreiben der Geschichte soweit möglich nachgeführt. Stand: `main` auf 2.4.6 (Release `v2.4.6`), `develop` mit
Status-Commits darüber, m141-auftrag gepusht. Offene Punkte unverändert in `CHECKLISTE.md`.

## 2026-12-04 16:01 CET

**Prompt:** «jetzt würde ich gerne eine anleitung haben als lp, was muss ich machen, um den kurs vorzubereiten»

**Zusammenfassung:** Anleitung für die Lehrperson im privaten Repo `m141-auftrag` als `VORBEREITUNG.md` geschrieben
(nicht in Durchblick, weil öffentlich und `docs/` an Lernende geht). Dort auch Durchblick-Version und
Archiv-Befehl im Lehrpersonen-Baustein nachgeführt.

## 2026-12-04 11:08 CET

**Prompt:** «mach den offenen punkt»

**Zusammenfassung:** Ganzen Rechner nach Klonen von Durchblick durchsucht: nur `~/durchblick`, bereits auf der neuen
Geschichte. Andere Rechner sind von hier nicht erreichbar, darum Abschnitt «Geschichte umgeschrieben» mit
Neu-Klonen und Erkennungsmerkmal in `UEBERNAHME.md`. Checklisten-Punkt abgehakt.

## 2026-12-04 11:05 CET

**Prompt:** «sicherung löschen»

**Zusammenfassung:** `~/durchblick-sicherung-vor-bereinigung-2026-12-04.git` und die Arbeitskopie im Scratchpad gelöscht. Die Lösung liegt weiter in `~/m141-auftrag/lehrperson/loesung/`.

## 2026-12-04 11:04 CET

**Prompt:** «ich werde beim suport das nicht löschen lassen, das passt so»

**Zusammenfassung:** Entscheid festgehalten: kein Antrag beim GitHub-Support, die alten Commits hinter den PRs bleiben. Punkt in der Checkliste als entschieden abgelegt.

## 2026-12-04 10:46 CET

**Prompt:** «git geshcichte säubern»

**Zusammenfassung:** Git-Geschichte mit `git filter-repo` umgeschrieben: `tests/fixtures/schema_sqlite.sql` aus allen
Commits entfernt, in allen alten Fassungen von `tests/test_dbms_echt.py` die Schlüssel von Usr/Grp/Type/Data/Meta
gestrichen. Aktueller Stand von `main` und `develop` unverändert (gleiche Bäume). Force-Push von `main`, `develop`
und allen Tags v2.0–v2.4.6, Releases bleiben. Sicherung vorher: `~/durchblick-sicherung-vor-bereinigung-2026-12-04.git`.
CI grün. Grenze: Die 13 alten PRs (`refs/pull/*`) halten die alten Commits auf GitHub fest, per Commit-Nummer
noch abrufbar; entfernen kann das nur der GitHub-Support. Andere Klone müssen neu geklont werden.

## 2026-12-04 10:42 CET

**Prompt:** «m141-auftrag pushen»

**Zusammenfassung:** Commit `921113f` (Musterlösung in `lehrperson/loesung/`) im privaten Repo `m141-auftrag` auf `main` gepusht.

## 2026-12-04 10:23 CET

**Prompt:** «lösung ins private repo verschieben»

**Zusammenfassung:** Version 2.4.6. Musterlösung (SQLite-Schema mit Schlüsseln/Fremdschlüsseln, Schemas für
MariaDB/MySQL, PostgreSQL, SQL Server, Oracle, Firebird, Import-Code) nach `~/m141-auftrag/lehrperson/loesung/`
kopiert. In Durchblick: `schema_sqlite.sql` gelöscht, neutrales `testschema_sqlite.sql` ohne Schlüssel,
Doppelte filtert `helpers.tabellen_fuellen`, DBMS-Testschemas ohne Schlüssel (ausser Tag/DataTag).
Neuer Test prüft das. pytest, E2E und `pruefen.sh` grün. Offen: alte Commits/Tags enthalten die Lösung noch.

## 2026-12-04 10:13 CET

**Prompt:** «pppppppppppppppppunkt 2 und 5 bitte machen»

**Zusammenfassung:** Version 2.4.5. Punkt 2: Browser-Test lokal grün, neuer CI-Job «browser» (Playwright/Chromium,
Screenshots als Artefakt). Punkt 5: `tests/` (Musterlösung) und Entwicklungsdateien per `export-ignore` aus
`git archive` und Release-ZIPs ausgeschlossen, Test `tests/test_lernende.py`, LEHRPERSONEN.md nachgeführt.
Installer enthielt `tests/` schon vorher nicht. Offen: Repo ist öffentlich, die Lösung bleibt dort und in der
Git-Geschichte sichtbar (neuer Punkt in der Checkliste).

## 2026-12-04 10:08 CET

**Prompt:** «was sind offene aufgaben»

**Zusammenfassung:** Offene Punkte aus `CHECKLISTE.md` aufgelistet (8 offen), nichts geändert.

## 2026-12-02 20:57 CET

**Prompt:** «für heute reich ende»

**Zusammenfassung:** Sitzung beendet. Stand: `develop` und `main` auf 2.4.4, Release `v2.4.4` veröffentlicht,
keine offenen PRs. Offene Punkte unverändert in `CHECKLISTE.md`.

## 2026-12-02 17:21 CET

**Prompt:** «weitermachen»

**Zusammenfassung:** `main` auf 2.4.3 nachgezogen (CI auf `develop` war grün). Die neuen Dependabot-PRs #9–#13
(pyyaml, pyodbc, oracledb, httpx, bandit; alle grün, Ziel `develop`) gesammelt als Version 2.4.4 übernommen,
Versionsangaben in README/Doku nachgeführt, `pruefen.sh` grün. PRs nach dem Push geschlossen.

## 2026-12-02 14:58 CET

**Prompt:** «fortnite-variante auch ganz durchspielen»

**Zusammenfassung:** Fortnite-Variante wie Lernende durchgespielt (ZIP aus gamegrab, `projekt.txt`, eigener Clip in
`taenze/`, Werkstatt 1–3 mit Auftrag «eSport-Verein», Import, Kontrolle): 0 Fehler, 0 Warnungen, Besitzer
gamer/coach/vorstand, versteckte Dateien gefunden, Clip als `video/webm` in der Galerie (81 Medien), Autor mit
angepasster Abfrage. Gefunden: `cleanSegment` liess «_» vor der Endung stehen (`turnier_.clip.webm`), entgegen dem
eigenen Kommentar → 2.4.3 mit Node-Test. In DataGrappler 1.3.2: Tänze «null» (API-Platzhalter) übersprungen.

## 2026-12-02 14:46 CET

**Prompt:** «fussball-varianten einmal ganz durchspielen»

**Zusammenfassung:** Alle vier Ligen (CH, DE, EN, ES) ganz durchgespielt: gamegrab (2 Saisons) → `projekt.txt` →
Werkstatt 1–3 im Browser mit Auftrag «Fussballverein» → Import SQLite → Kontrolle. Ergebnis: 0 Fehler, 0 Warnungen,
Besitzer mitglied/praesident richtig, versteckte Dateien per Kontroll-SQL gefunden, gleiche Wappen = gleicher Hash
(CH 39 Pfade/28 Inhalte), Galerie zeigt die Wappen, keine Konsolenfehler. Gefunden und behoben: (1) Autor erscheint
nur mit angepasster Abfrage `project.author` – Auftrag sagt es jetzt; (2) `.gitignore` von gamegrab landete als
`gitignore` (Typ unbekannt) im Archiv – Werkstatt 1 überspringt Git-Dateien (2.4.2), gamegrab-ZIP ohne `.gitignore`;
(3) leere `stadien.csv` – gamegrab schreibt leere Tabellen nicht mehr (1.3.1). Zweiter Durchlauf sauber.
Skript: `m141-auftrag/werkzeuge/durchspielen.py`.

## 2026-12-02 14:30 CET

**Prompt:** «was ist der aktuelle stand» (vorher: «in actions war ein hinweis»)

**Zusammenfassung:** Release `v2.4.1` veröffentlicht, Dependabot-PRs #2–#8 übernommen und geschlossen, Dependabot
läuft jetzt auf `develop` (keine offenen PRs). DataGrappler: Push-Läufe funktionieren nach Bestätigung des Hinweises
im Actions-Tab. Alle drei Repos sauber und gepusht, CI grün. Stand berichtet.

## 2026-12-02 14:14 CET

**Prompt:** «ja, dependabot PRs mergen wenn grün, vorher noch was muss ich unter settings machen bei datagrappler»

**Zusammenfassung:** Die 7 Dependabot-PRs (#2–#8) zielten auf `main`; ein Merge dort hätte `develop` übersprungen
und den Installer im bestehenden Release `v2.4` ersetzt. Darum alle Änderungen gemeinsam auf `develop` als
Version 2.4.1 übernommen (Mindestversionen, `upload-artifact` v7), `dependabot.yml` mit `target-branch: develop`.
Lokal grün mit 3.11, 3.14, 3.15. PRs nach dem Release mit Verweis geschlossen. DataGrappler: Einstellungen per API
unauffällig, Workflow aus-/eingeschaltet, Push löst weiterhin nichts aus – Nutzer soll im Actions-Tab nach einem Hinweis schauen.

## 2026-12-02 14:07 CET

**Prompt:** «wenn grün, main pushen» und «was ist der aktuelle stand»

**Zusammenfassung:** CI für 2.4 grün (pruefen und datenbanken mit 3.11 und 3.15.2, Installer mit 3.15.2); `main`
nachgezogen, Release `v2.4` mit `Durchblick-Setup-2.4.exe` veröffentlicht. DataGrappler `main` (1.3.0) grün.
Dependabot hat 7 Pull Requests geöffnet (#2–#8, alle Prüfungen grün), noch nicht gemergt.

## 2026-12-02 13:55 CET

**Prompt:** «bitte keine alten python mehr verwenden in keinem projekt»

**Zusammenfassung:** Version 2.4: Mindestversion Python 3.11 (3.9 und 3.10 ohne Pflege seit Oktober 2025/2026).
CI auf `ubuntu-latest` mit 3.11 und `3.x` + `check-latest` (auch Job «datenbanken»), Abbruch wenn nicht neuestes
Python (`scripts/neueste_versionen.py`), wöchentlicher Lauf, Dependabot. Installer mit neuestem Python (statt 3.12).
Startskripte (.bat/.command) melden zu altes Python, Doku/README/UEBERNAHME/CLAUDE.md nachgeführt, `firebirdsql`
ohne 3.9-Sonderfall. Lokal geprüft mit 3.11.18, 3.14 und 3.15.2: alles grün. Gleiche Regel in DataGrappler (1.3.0)
und m141-auftrag (`bauen.py` bricht unter 3.11 ab); globale Regel in der persönlichen CLAUDE.md ergänzt.

## 2026-12-02 13:39 CET

**Prompt:** «du kannst gerne die bentuzer ung benutzergruppen pro auftrag und so passend irgendwie anpassen und dann auch die daten beim genreriene so beschreiben, entsprechend den kundenaufträgen, damit dass irgendwie sinn macht, data grappler kaönntest du versionen auf aktuelle versionen setzen ubuntu und python das aktuelle enhemen und prüfen dassa es immer aktueles nimmt»

**Zusammenfassung:** Version 2.3 «Kundenaufträge in der Werkstatt»: neue Datei `web/js/auftraege.js` mit drei
Aufträgen (Dateiwerk unverändert, eSport-Verein, Fussballverein) – Benutzer, uid, Gruppen, gid, Rechte, Rollen und
Ablage der versteckten Geburtstagsdateien. Auswahl oben in der Werkstatt mit Tabelle (Benutzer/Rolle), gilt für
Schritt 1–3 und wird gemerkt; Prüfung meldet CSV eines anderen Auftrags. Tests: Node-Test `auftraege.test.mjs`,
`test_web.py`, Browsertest (Playwright) mit Auftrag Fussball und falschem Auftrag – alles grün. Doku (Anleitung,
Lehrpersonen ohne versteckte Pfade), CHANGELOG, Version 2.3. DataGrappler 1.2.0 (neuestes Ubuntu/Python) und
m141-auftrag (Auftrag pro Variante) nachgeführt. Gepusht inkl. `main` (Release 2.3).

## 2026-12-02 13:18 CET

**Prompt:** «1 und dann 2 und bitte deutschen fussball, spanischen fussball und englischen fussball und schweizer fussball
und dann alels pushen was nötig in allen projekten die du machst, immer alles in einem status dokuemnt ablegen»

**Zusammenfassung:** Keine Code-Änderung in Durchblick. Arbeit in den Nachbarprojekten, je mit eigener `STATUS.md`:

- **DataGrappler** (`~/DataGrappler`, 1.1.0): Super League/Challenge League über Football.TXT (`ch.1`, `ch.2`), 65 Tests grün.
- **m141-auftrag:** veraltete Punkte nach 2.2 korrigiert; vier Fussball-Varianten (CH, DE, EN, ES).
  Werkstatt-Benutzer `gamer`, weil die Werkstatt nur admin, traeumer, gamer, coder kennt.
- Alles gepusht: Durchblick `develop`/`main` (nur Markdown), DataGrappler `develop`/`main`, m141-auftrag `main`.

## 2026-12-02 13:07 CET

**Prompt:** «braucht es für durchblick noch neue kundendaten?»

**Zusammenfassung:** Nein, Durchblick ist datenunabhängig (Kundenmodell «dateiarchiv», beliebige Dateien).
Kundenvarianten leben in `m141-auftrag` (Dateiwerk, Fortnite); dort sind zwei weitere Varianten offen
(Minecraft, Fussball, Pokémon), Daten via DataGrappler. Veraltete Punkte in `m141-auftrag` gefunden (Oracle/Firebird/MySQL 8 schon in 2.2).

## 2026-12-02 13:03 CET

**Prompt:** «gerne, dann datagrappler ist das nnicht gut https://github.com/vonam-git/DataGrappler.git oder brauchst du eine gamegrappler, dann kannst du vielleicht den datagrappler erweitern?»

**Zusammenfassung:** `develop` gepusht, `main` per Fast-Forward nachgezogen (nur Markdown, kein Installer-Build).
DataGrappler geprüft: Das Repo enthält «gamegrab» bereits; ein separates Tool braucht es nicht.
Tests dort 61/61 grün. Super League gibt es bei openfootball nur als TXT; Checkliste nachgeführt.

## 2026-12-02 13:00 CET

**Prompt:** «das passt so»

**Zusammenfassung:** Status-Protokoll eingerichtet, in `entwicklung/` statt `docs/`, weil `docs/` in den Installer
für Lernende kommt. `STATUS.md` und `CHECKLISTE.md` angelegt, offene Punkte aus `PROTOKOLL.md` in die Checkliste verschoben.

## 2026-12-02 12:55 CET

**Prompt:** «was ist der aktuelle stand»

**Zusammenfassung:** Stand berichtet: Version 2.2 veröffentlicht, `develop` = `main` = `f496f1b`, CI grün gegen
7 DBMS. Offene Punkte aufgelistet. Vorschlag, die Status-Dateien in `entwicklung/` statt `docs/` zu führen.
