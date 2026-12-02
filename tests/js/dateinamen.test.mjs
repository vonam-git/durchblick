// Test: Werkstatt 1 – Datei- und Ordnernamen bereinigen, Systemdateien überspringen.
// Ausführen: node tests/js/dateinamen.test.mjs
import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';

const quelle = readFileSync(new URL('../../web/js/compressor.js', import.meta.url), 'utf8');
// nur die Hilfsfunktionen vor der Oberfläche laden
const ctx = vm.createContext({});
vm.runInContext(quelle.split('function changeExt')[0], ctx, { filename: 'compressor.js' });
const clean = s => vm.runInContext('cleanSegment(' + JSON.stringify(s) + ')', ctx);
const junk = s => vm.runInContext('cmpIsJunk(' + JSON.stringify(s) + ')', ctx);

const faelle = {
  'Kaktus Kalle (Gold).PNG': 'kaktus_kalle_gold.png',
  'Mein Tanz (Turnier).mp4': 'mein_tanz_turnier.mp4',
  'Grüne Wiese – Teil 2.JPG': 'gruene_wiese_teil_2.jpg',
  'v1.2 (neu).tar': 'v1.2_neu.tar',
  'Ordner (alt)': 'ordner_alt',
  '.versteckt': 'versteckt',
  '(((': 'datei'
};
for (const [ein, aus] of Object.entries(faelle)) assert.equal(clean(ein), aus, ein);

for (const p of ['a/.DS_Store', 'fortnite/.gitignore', 'x/.gitkeep', '__MACOSX/a.png', 'b/Thumbs.db']) {
  assert.ok(junk(p), p + ' wird übersprungen');
}
for (const p of ['a/gitignore.txt', 'fortnite/skins/a.png']) assert.ok(!junk(p), p + ' bleibt');

console.log('Dateinamen-Test ok (' + Object.keys(faelle).length + ' Namen)');
