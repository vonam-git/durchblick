# Status Durchblick

Jeder Prompt an Claude mit kurzer Zusammenfassung, **neueste oben**.
Offene Punkte stehen in [`CHECKLISTE.md`](CHECKLISTE.md), Sitzungen ausführlich in [`PROTOKOLL.md`](PROTOKOLL.md).
Dieser Ordner gehört nicht in die Version für Lernende.

---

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
Kundenvarianten leben in `m141-auftrag` (SurseeData, Fortnite); dort sind zwei weitere Varianten offen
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

**Zusammenfassung:** Stand berichtet: Version 2.2 veröffentlicht, `develop` = `main` = `4e3d7ea`, CI grün gegen
7 DBMS. Offene Punkte aufgelistet. Vorschlag, die Status-Dateien in `entwicklung/` statt `docs/` zu führen.
