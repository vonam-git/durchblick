---
description: Eintrag für diese Sitzung in entwicklung/PROTOKOLL.md anhängen
---

Hänge in `entwicklung/PROTOKOLL.md` einen Eintrag für diese Sitzung an, nach dem
Schema in `CLAUDE.md` (Abschnitt «Protokoll führen»):

1. Zeit holen: `TZ=Europe/Zurich date '+%Y-%m-%d %H:%M'`.
2. Commits dieser Sitzung ermitteln: `git log --oneline` seit dem letzten Commit,
   der im Protokoll steht.
3. Den Eintrag oberhalb der Vorlage (`<!-- Vorlage …`) und nach dem letzten Eintrag
   einfügen: Überschrift `## <Zeit> · <Kurztitel>`, Anfrage(n), Ergebnis kurz
   zusammengefasst, Commits.
4. In `entwicklung/CHECKLISTE.md` Erledigtes abhaken und Neues ergänzen.
5. Das Protokoll committen (Titel «Protokoll: <Kurztitel>») und auf `develop` pushen.
   Falls `main` mit `develop` gleich ist, auch `main` nachziehen. Bei reinen
   `.md`-Änderungen wird kein Installer gebaut.

Zusätzliche Hinweise des Benutzers: $ARGUMENTS
