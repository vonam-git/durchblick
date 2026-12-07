# Testliste Windows

Einmal vor dem Kurs auf einem echten Windows-Rechner durchgehen, am besten auf einem Schulgerät
mit dem Konto einer lernenden Person (ohne Administratorrechte). Dauer: etwa 45 Minuten.
Fehler mit Bildschirmfoto und dem Text aus **Protokoll → Kopieren** notieren.

Rechner: ____________ · Windows-Version (`winver`): ____________ · Durchblick-Version: ________ · Datum: ________

## 1. Installation

- [ ] `Durchblick-Setup-<Version>.exe` von den Releases herunterladen
- [ ] SmartScreen-Warnung erscheint, **Weitere Informationen → Trotzdem ausführen** funktioniert
- [ ] Installation **ohne Administratorrechte** möglich (Frage «nur für mich installieren»)
- [ ] Häkchen «Verknüpfung auf dem Desktop» setzt ein Desktop-Symbol mit Durchblick-Icon
- [ ] «Durchblick jetzt starten» am Ende öffnet das Control Panel
- [ ] Startmenü enthält: Durchblick, Durchblick-Ordner, Anleitung, Deinstallieren
- [ ] Nach dem ersten Start existiert `Dokumente\Durchblick` mit `durchblick.conf.yml`, `theme\eigenes.css`, `docs\`
- [ ] Bei OneDrive-Umleitung von «Dokumente»: der Ordner liegt im OneDrive-Dokumente-Ordner

## 2. Control Panel: Darstellung

- [ ] Titel zeigt «Durchblick Control Panel <Version>»
- [ ] Schrift scharf, nichts abgeschnitten, bei 100 % und bei 150 % Skalierung (Anzeigeeinstellungen)
- [ ] Fenster lässt sich verkleinern, bei Mindestgrösse ist alles lesbar
- [ ] Umschalter **Hell / Dunkel** wechselt alle Seiten, Einstellung bleibt nach Neustart
- [ ] Emojis und Symbole in der Seitenleiste werden angezeigt (keine leeren Kästchen)
- [ ] Tasten **Alt+1** bis **Alt+6** wechseln die Seiten

## 3. Server

- [ ] **Starten**: Status wird grün, die Adresse `http://127.0.0.1:3000` erscheint
- [ ] Windows-Firewall fragt **nicht** nach (der Server hört nur auf 127.0.0.1)
- [ ] Browser öffnet sich automatisch (wenn das Häkchen gesetzt ist)
- [ ] **Neustart** und **Stoppen** funktionieren, im Task-Manager bleibt kein `durchblick-server.exe` übrig
- [ ] Zweites Panel öffnen, während der Server läuft: verständliche Meldung, kein Absturz
- [ ] Port 3000 belegt (z.B. anderes Programm): verständliche Meldung im Protokoll
- [ ] Panel mit dem X schliessen, während der Server läuft: Server wird beendet

## 4. Werkstatt im Browser (Edge und Chrome)

- [ ] Kundenauftrag wählen (z.B. «Minecraft-Server – Weltenarchiv»), Benutzertabelle passt
- [ ] Schritt 1: eigenen Ordner mit Bildern und Umlauten im Namen (z.B. `Ferien Zürich`) verkleinern, ZIP herunterladen
- [ ] Schritt 2: CSV generieren und herunterladen, öffnet sich in Excel mit richtigen Umlauten
- [ ] Schritt 3: dieselbe CSV prüfen → 0 Fehler, 0 Warnungen
- [ ] Auftrag bleibt nach dem Neuladen der Seite gewählt

## 5. Datenbank (mindestens das DBMS, das im Kurs verwendet wird)

DBMS: ____________

- [ ] **Konfiguration**: DSN, Benutzer, Passwort eintragen, **Strg+S** speichert
- [ ] **🔒 Persönliche Kopie** legt `durchblick.conf.local.yml` an, Panel verwendet sie danach
- [ ] **YAML prüfen** meldet einen absichtlich eingebauten Einrückungsfehler verständlich
- [ ] **Prüfen → Verbindung testen**: OK
- [ ] **Alle Queries prüfen**: Liste mit OK/Fehler, Doppelklick öffnet die Query im Query-Tester
- [ ] **Query-Tester**: eigene Abfrage ausführen, Ergebnis als Tabelle
- [ ] Galerie im Browser zeigt die importierten Daten
- [ ] **System**: Python-Version und Treiber werden angezeigt, «Installationsbefehl kopieren» füllt die Zwischenablage

## 6. Eigenes Design

- [ ] **Eigene Gestaltung → Öffnen** öffnet den Theme-Ordner im Explorer
- [ ] Änderung in `eigenes.css` (z.B. Hintergrundfarbe) ist nach dem Neuladen im Browser sichtbar
- [ ] **Anleitungen** öffnet den Doku-Ordner, `ANLEITUNG.md` lässt sich lesen

## 7. Update und Deinstallation

- [ ] Neuere Version über die alte installieren: `durchblick.conf.local.yml` und `eigenes.css` bleiben erhalten
- [ ] Deinstallieren bei laufendem Server: Server wird beendet, Programmordner ist danach weg
- [ ] Nach der Deinstallation bleibt `Dokumente\Durchblick` mit den eigenen Dateien erhalten

## Ergebnis

- [ ] alles in Ordnung
- [ ] Fehler gefunden (unten beschreiben und in `CHECKLISTE.md` eintragen)

Notizen:
