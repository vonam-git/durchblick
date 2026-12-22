'use strict';

/* ============================================================
   Durchblick Werkstatt - Kundenaufträge
   Jeder Auftrag legt fest, welche Benutzer und Gruppen es im
   Archiv des Kunden gibt, welche Rechte ihre Dateien haben und
   wo die versteckten Geburtstagsdateien liegen. Gilt für alle
   drei Schritte der Werkstatt (Rohdaten, CSV generieren, prüfen).

   Die Zuordnung erfolgt über den Verzeichnisnamen im Pfad:
   …/Files/<benutzer>/… gehört <benutzer>. Dateien ausserhalb
   der Benutzerordner gehören dem Standardbenutzer.
   mode wird wie Pythons oct(st_mode) formatiert (0o1007xx).
   ============================================================ */
const AUFTRAEGE = {
  surseedata: { // Kennung bleibt (gespeicherte Auswahl); Name seit 2.5.2 «Dateiwerk AG»
    titel: 'Dateiwerk AG – Dateiarchiv (Standard)',
    kunde: 'Dateiwerk AG, IT-Dienstleister',
    beschreibung: 'Abzug aus dem Dateiserver der Dateiwerk AG: Projektdateien, Bilder, Lizenzen und Spiele der Mitarbeitenden.',
    benutzer: [
      { user: 'admin',    uid: 1001, group: 'admin_L',    gid: 99, mode: '0o100700', rolle: 'Administration: Lizenzen und Konfiguration' },
      { user: 'traeumer', uid: 1000, group: 'traeumer_L', gid: 98, mode: '0o100750', rolle: 'Projektleitung: Dokumente und Bilder', aliase: ['träumer'] },
      { user: 'gamer',    uid: 999,  group: 'admin_L',    gid: 99, mode: '0o100770', rolle: 'Spiele und Medien' },
      { user: 'coder',    uid: 998,  group: 'coder_L',    gid: 97, mode: '0o100755', rolle: 'Entwicklung: Quellcode' }
    ],
    standard: 'traeumer',
    projekt: 'gamer',
    versteckt: { txt: 'gamer/wesnoth-1.14.7/data', html: 'admin/licenses/hidden' }
  },
  esport: {
    titel: 'eSport-Verein – Medienarchiv',
    kunde: 'E-Sport-Verein (z.B. eSport Club Rheintal)',
    beschreibung: 'Medienarchiv eines E-Sport-Vereins: Skins, Clips und Item-Listen der Teams, Taktik des Coachs, Verträge des Vorstands.',
    benutzer: [
      { user: 'vorstand', uid: 2001, group: 'vorstand_L', gid: 201, mode: '0o100700', rolle: 'Vorstand: Verträge und Sponsoren (privat)' },
      { user: 'coach',    uid: 2002, group: 'team_L',     gid: 202, mode: '0o100750', rolle: 'Coach: Taktik und Aufstellungen (Team darf lesen)' },
      { user: 'gamer',    uid: 2003, group: 'team_L',     gid: 202, mode: '0o100770', rolle: 'Spielerinnen und Spieler: Skins, Clips, Listen (Team darf ändern)' },
      { user: 'media',    uid: 2004, group: 'media_L',    gid: 203, mode: '0o100755', rolle: 'Social Media: öffentliche Bilder (alle dürfen lesen)' }
    ],
    standard: 'media',
    projekt: 'gamer',
    versteckt: { txt: 'coach/taktik/replays', html: 'vorstand/vertraege/hidden' }
  },
  fussball: {
    titel: 'Fussballverein – Saisonarchiv',
    kunde: 'Fanclub oder Tippverein (z.B. Tippgemeinschaft Anstoss Olten)',
    beschreibung: 'Saisonarchiv eines Fussball-Fanclubs: Vereinswappen, Spielpläne und Resultate, Tipps der Mitglieder, Protokolle des Präsidiums.',
    benutzer: [
      { user: 'praesident', uid: 3001, group: 'vorstand_L',   gid: 301, mode: '0o100700', rolle: 'Präsidium: Protokolle (privat)', aliase: ['präsident'] },
      { user: 'kassier',    uid: 3002, group: 'vorstand_L',   gid: 301, mode: '0o100750', rolle: 'Kasse: Beiträge und Einsätze (Vorstand darf lesen)' },
      { user: 'mitglied',   uid: 3003, group: 'mitglieder_L', gid: 302, mode: '0o100770', rolle: 'Mitglieder: Wappen, Spielpläne, Tipps (Mitglieder dürfen ändern)' },
      { user: 'gast',       uid: 3004, group: 'gaeste_L',     gid: 303, mode: '0o100755', rolle: 'Gäste: öffentliche Bilder (alle dürfen lesen)' }
    ],
    standard: 'gast',
    projekt: 'mitglied',
    versteckt: { txt: 'mitglied/saisonarchiv/statistik', html: 'praesident/protokolle/hidden' }
  },
  minecraft: {
    titel: 'Minecraft-Server – Weltenarchiv',
    kunde: 'Community-Server einer Klasse oder eines Jugendtreffs (z.B. Blockwerk Langenthal)',
    beschreibung: 'Archiv eines Minecraft-Community-Servers: eigene Skins, Screenshots und Welten der Spielenden, Baupläne des Bauteams, Konfiguration und Backups des Betreibers.',
    benutzer: [
      { user: 'betreiber', uid: 4001, group: 'betrieb_L', gid: 401, mode: '0o100700', rolle: 'Serverbetrieb: Konfiguration, Whitelist, Backups (privat)' },
      { user: 'bauteam',   uid: 4002, group: 'server_L',  gid: 402, mode: '0o100750', rolle: 'Bauteam: Baupläne und Schematics (Server-Gruppe darf lesen)' },
      { user: 'spieler',   uid: 4003, group: 'server_L',  gid: 402, mode: '0o100770', rolle: 'Spielende: Skins, Screenshots, Welten (Server-Gruppe darf ändern)' },
      { user: 'besucher',  uid: 4004, group: 'web_L',     gid: 403, mode: '0o100755', rolle: 'Website: öffentliche Bilder (alle dürfen lesen)' }
    ],
    standard: 'besucher',
    projekt: 'spieler',
    versteckt: { txt: 'spieler/welten/region', html: 'betreiber/backups/hidden' }
  }
};

const AUFTRAG_STANDARD = 'surseedata';
let auftragAktiv = AUFTRAG_STANDARD;
let USER_RULES = {};
let DEFAULT_OWNER = null;

function auftrag(key) {
  return AUFTRAEGE[key || auftragAktiv] || AUFTRAEGE[AUFTRAG_STANDARD];
}

function regelnFuer(a) {
  const regeln = {};
  for (const b of a.benutzer) {
    const r = { user: b.user, uid: b.uid, group: b.group, gid: b.gid, mode: b.mode };
    regeln[b.user] = r;
    for (const alias of b.aliase || []) regeln[alias] = r;
  }
  return regeln;
}

/* Auftrag wechseln. Gibt den gültigen Schlüssel zurück (unbekannt -> Standard). */
function setzeAuftrag(key) {
  auftragAktiv = AUFTRAEGE[key] ? key : AUFTRAG_STANDARD;
  const a = auftrag();
  USER_RULES = regelnFuer(a);
  // eigenes Objekt: Dateien ausserhalb der Benutzerordner (der Prüfer erkennt sie daran)
  DEFAULT_OWNER = Object.assign({}, USER_RULES[a.standard]);
  return auftragAktiv;
}

function ownerForPath(p) {
  for (const seg of p.split('/')) {
    if (Object.prototype.hasOwnProperty.call(USER_RULES, seg)) return USER_RULES[seg];
  }
  return DEFAULT_OWNER;
}

/* Pfade der versteckten Geburtstagsdateien, stamp = TTMMJJJJ */
function verstecktePfade(prefix, stamp, key) {
  const v = auftrag(key).versteckt;
  return {
    txt: '/' + prefix + 'Files/' + v.txt + '/' + stamp + '.txt',
    html: '/' + prefix + 'Files/' + v.html + '/' + stamp + '.html'
  };
}

function verstecktRegex(key) {
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const v = auftrag(key).versteckt;
  return {
    txt: new RegExp('/Files/' + esc(v.txt) + '/(\\d{8})\\.txt$'),
    html: new RegExp('/Files/' + esc(v.html) + '/(\\d{8})\\.html$')
  };
}

setzeAuftrag(AUFTRAG_STANDARD);

/* ---------- Oberfläche: Auswahl oben in der Werkstatt ---------- */
(function () {
  if (typeof document === 'undefined' || typeof document.getElementById !== 'function') return;
  const SPEICHER = 'durchblick.auftrag';

  function lies() { try { return localStorage.getItem(SPEICHER); } catch (e) { return null; } }
  function merke(k) { try { localStorage.setItem(SPEICHER, k); } catch (e) { /* privat */ } }

  function zelle(tr, text, tag) {
    const td = document.createElement(tag || 'td');
    td.textContent = text;
    tr.appendChild(td);
  }

  function zeige() {
    const a = auftrag();
    const info = document.getElementById('auftragBeschreibung');
    if (info) info.textContent = a.beschreibung;
    const tbody = document.getElementById('auftragBenutzer');
    if (tbody) {
      tbody.textContent = '';
      for (const b of a.benutzer) {
        const tr = document.createElement('tr');
        zelle(tr, b.user + (b.user === a.standard ? ' ★' : ''));
        zelle(tr, String(b.uid));
        zelle(tr, b.group + ' (' + b.gid + ')');
        zelle(tr, b.mode.slice(-3));
        zelle(tr, b.rolle);
        tbody.appendChild(tr);
      }
    }
    const std = document.getElementById('auftragStandard');
    if (std) std.textContent = a.standard;
    // Schritt 1: Benutzerauswahl
    const sel = document.getElementById('cmpUser');
    if (sel) {
      sel.textContent = '';
      for (const b of a.benutzer) {
        const o = document.createElement('option');
        o.value = b.user;
        o.textContent = b.user + ' (uid ' + b.uid + ')';
        o.title = b.rolle;
        sel.appendChild(o);
      }
      sel.value = a.projekt;
    }
  }

  document.addEventListener('DOMContentLoaded', () => {
    const sel = document.getElementById('werkstattAuftrag');
    setzeAuftrag(lies() || AUFTRAG_STANDARD);
    if (sel) {
      for (const [k, a] of Object.entries(AUFTRAEGE)) {
        const o = document.createElement('option');
        o.value = k;
        o.textContent = a.titel;
        sel.appendChild(o);
      }
      sel.value = auftragAktiv;
      sel.addEventListener('change', () => {
        merke(setzeAuftrag(sel.value));
        zeige();
        document.dispatchEvent(new CustomEvent('durchblick:auftrag', { detail: auftragAktiv }));
      });
    }
    zeige();
  });
})();
