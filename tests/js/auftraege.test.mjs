// Test: Kundenaufträge (auftraege.js) – Benutzer, Gruppen, Rechte und versteckte Pfade.
// Ausführen: node tests/js/auftraege.test.mjs
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';

const root = new URL('../../web/js/', import.meta.url);
const ctx = vm.createContext({ document: { addEventListener() {} }, window: {}, console });
vm.runInContext(readFileSync(new URL('auftraege.js', root), 'utf8'), ctx, { filename: 'auftraege.js' });
const run = code => vm.runInContext(code, ctx);

const keys = run('Object.keys(AUFTRAEGE)');
assert.ok(keys.includes('surseedata') && keys.length >= 4, 'mindestens vier Aufträge');
assert.ok(!/Sursee|Seetal/.test(run('JSON.stringify(AUFTRAEGE)')), 'Namen ohne den bisherigen Ort (2.5.2)');

for (const k of keys) {
  const a = run(`AUFTRAEGE[${JSON.stringify(k)}]`);
  const namen = a.benutzer.map(b => b.user);
  assert.equal(new Set(namen).size, namen.length, k + ': Benutzernamen eindeutig');
  assert.equal(new Set(a.benutzer.map(b => b.uid)).size, namen.length, k + ': uid eindeutig');
  const gruppen = new Map();
  for (const b of a.benutzer) {
    assert.match(b.user, /^[a-z][a-z0-9_]*$/, k + ': Benutzername nur a-z, 0-9, _');
    assert.match(b.mode, /^0o1007[0-7]{2}$/, k + ': mode einer regulären Datei, Besitzer rwx');
    assert.ok(b.rolle, k + ': Rolle beschrieben');
    if (gruppen.has(b.group)) assert.equal(gruppen.get(b.group), b.gid, k + ': gid pro Gruppe gleich');
    gruppen.set(b.group, b.gid);
  }
  assert.equal(new Set(gruppen.values()).size, gruppen.size, k + ': gid pro Gruppe eindeutig');
  assert.ok(namen.includes(a.standard) && namen.includes(a.projekt), k + ': Standard- und Projektbenutzer existieren');
  for (const p of [a.versteckt.txt, a.versteckt.html]) {
    assert.ok(namen.includes(p.split('/')[0]), k + ': verstecktes Verzeichnis liegt in einem Benutzerordner');
  }

  assert.equal(run(`setzeAuftrag(${JSON.stringify(k)})`), k);
  const pf = run(`verstecktePfade('projekt/', '31122008')`);
  const re = run('verstecktRegex()');
  assert.equal(re.txt.exec(pf.txt)[1], '31122008');
  assert.equal(re.html.exec(pf.html)[1], '31122008');
  // Besitzer der versteckten Dateien = Benutzer ihres Ordners
  assert.equal(run(`ownerForPath(${JSON.stringify(pf.txt)}).user`), a.versteckt.txt.split('/')[0]);
  // Datei ausserhalb der Benutzerordner -> Standardbenutzer, als eigenes Objekt erkennbar
  assert.equal(run(`ownerForPath('/projekt/readme.txt') === DEFAULT_OWNER`), true);
  assert.equal(run(`DEFAULT_OWNER.user`), a.standard);
  assert.equal(run(`ownerForPath('/projekt/Files/${a.standard}/x.txt') === DEFAULT_OWNER`), false);
  // Pfade der anderen Aufträge passen nicht
  for (const k2 of keys.filter(x => x !== k)) {
    const fremd = run(`verstecktePfade('', '31122008', ${JSON.stringify(k2)}).txt`);
    assert.equal(re.txt.test(fremd), false, k + ': versteckter Pfad von ' + k2 + ' darf nicht passen');
  }
}

// Standard unverändert (bestehende CSVs und Raster bleiben gültig)
run(`setzeAuftrag('surseedata')`);
assert.deepEqual(JSON.parse(run(`JSON.stringify(ownerForPath('/x/Files/gamer/spiel/a.png'))`)),
  { user: 'gamer', uid: 999, group: 'admin_L', gid: 99, mode: '0o100770' });
assert.equal(run(`ownerForPath('/x/Files/träumer/a.png').user`), 'traeumer');
assert.equal(run(`verstecktePfade('p/', '01012009').txt`), '/p/Files/gamer/wesnoth-1.14.7/data/01012009.txt');
assert.equal(run(`verstecktePfade('p/', '01012009').html`), '/p/Files/admin/licenses/hidden/01012009.html');
// Minecraft: Spielende und Bauteam teilen die Server-Gruppe, Backups privat
run(`setzeAuftrag('minecraft')`);
assert.deepEqual(JSON.parse(run(`JSON.stringify(ownerForPath('/x/Files/spieler/skins/a.png'))`)),
  { user: 'spieler', uid: 4003, group: 'server_L', gid: 402, mode: '0o100770' });
assert.equal(run(`ownerForPath('/x/Files/bauteam/plan.txt').group`), 'server_L');
assert.equal(run(`verstecktePfade('p/', '01012009').html`), '/p/Files/betreiber/backups/hidden/01012009.html');
assert.equal(run(`ownerForPath('/p/Files/betreiber/backups/hidden/01012009.html').mode`), '0o100700');
// unbekannter Auftrag -> Standard; «constructor» o.ä. ist kein Benutzer
assert.equal(run(`setzeAuftrag('gibtsnicht')`), 'surseedata');
assert.equal(run(`ownerForPath('/x/constructor/a.txt') === DEFAULT_OWNER`), true);

console.log('auftraege.test.mjs: ' + keys.length + ' Aufträge ok');
