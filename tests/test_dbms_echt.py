"""Durchblick gegen echte Datenbanken testen (MariaDB, MySQL, PostgreSQL, SQL Server,
Oracle, Firebird). Läuft nur, wenn Verbindungsangaben in der Umgebung stehen, z.B.

    DURCHBLICK_ECHT_ORACLE="DBI:Oracle:service=FREEPDB1;host=127.0.0.1|test|geheim"

(Format: DSN|Benutzer|Passwort). Ohne Server geht es mit SQLite:

    DURCHBLICK_ECHT_SQLITE="DBI:SQLite:dbname=/tmp/echt.db||" python -m pytest tests/test_dbms_echt.py
 In GitHub Actions setzt der Job «datenbanken» in
.github/workflows/pruefen.yml alle Variablen und startet die Server als Container.

Pro DBMS wird ein kleines Testschema angelegt, mit Beispieldaten gefüllt und dann die
ganze Weboberfläche über die API geprüft, mit Queries im Dialekt des DBMS. Diese Queries
entsprechen den Beispielen in den Kommentaren von durchblick.conf.yml.
"""

import os
import time
from pathlib import Path

import pytest
import yaml

import durchblick_db as db
import helpers

ROOT = Path(__file__).resolve().parent.parent
GROSS = os.urandom(200_000)  # schlecht komprimierbar: ergibt ~270 KB Base64-Text


def _dialekte():
    """Unterschiede der DBMS. Platzhalter {S} = Spalte size, {T} = Spalte time."""
    mysql = {
        "ddl": [
            "create table Usr (uid int primary key, name varchar(50) not null unique)",
            "create table Grp (gid int primary key, name varchar(50) not null unique)",
            "create table Type (name varchar(100) primary key)",
            "create table Data (digest char(32) primary key, size bigint not null, "
            "type varchar(100), content longtext not null)",
            "create table Meta (path varchar(700) primary key, digest char(32) not null, size bigint, "
            "type varchar(100), perm varchar(12), usr int, grp int, time bigint, compression decimal(10,2))",
            "create table Tag (name varchar(100) primary key)",
            "create table DataTag (data char(32) not null, tag varchar(100) not null, primary key (data, tag))",
        ],
        "S": "size", "T": "time",
        "queries": {},  # die mitgelieferte Config ist für MySQL / MariaDB geschrieben
    }
    pg = {
        "ddl": [s.replace("longtext", "text") for s in mysql["ddl"]],
        "S": "size", "T": "time",
        "queries": {
            ("data", "sql_tag_insert_unique_bind"): "insert into Tag (name) values (?) on conflict do nothing;",
            ("data", "sql_datatag_insert_unique_bind"):
                "insert into DataTag (data, tag) values (?, ?) on conflict do nothing;",
        },
    }
    mssql = {
        "ddl": [
            "create table Usr (uid int primary key, name nvarchar(50) not null unique)",
            "create table Grp (gid int primary key, name nvarchar(50) not null unique)",
            "create table Type (name nvarchar(100) primary key)",
            "create table Data (digest char(32) primary key, size bigint not null, "
            "type nvarchar(100), content varchar(max) not null)",
            "create table Meta (path nvarchar(450) primary key, digest char(32) not null, size bigint, "
            "type nvarchar(100), perm varchar(12), usr int, grp int, time bigint, compression decimal(10,2))",
            "create table Tag (name nvarchar(100) primary key)",
            "create table DataTag (data char(32) not null, tag nvarchar(100) not null, primary key (data, tag))",
        ],
        "S": "size", "T": "time",
        "queries": {
            ("index", "sql_db_version"): "select @@version;",
            ("overview", "sql_data_contentsize_sum"): "select sum(cast(len(content) as bigint)) from Data;",
            ("overview", "sql_meta_contentsize_sum"):
                "select sum(cast(len(d.content) as bigint)) from Data d join Meta m on d.digest = m.digest;",
            ("browse", "sql_browseview_bind"):
                "select digest, path, size, type, perm, usr, grp, time, compression from Meta "
                "where path like ? order by path offset 0 rows fetch next ? rows only;",
            ("gallery", "sql_gallery_bind"):
                "select digest, path, type from Meta where (type like 'image/%' or type like 'video/%' "
                "or type like 'audio/%') and path like ? order by path offset 0 rows fetch next ? rows only;",
            ("data", "sql_tag_insert_unique_bind"):
                "merge into Tag as t using (select ? as name) as s on t.name = s.name "
                "when not matched then insert (name) values (s.name);",
            ("data", "sql_datatag_insert_unique_bind"):
                "merge into DataTag as t using (select ? as data, ? as tag) as s "
                "on t.data = s.data and t.tag = s.tag "
                "when not matched then insert (data, tag) values (s.data, s.tag);",
            ("raw", "sql_contenttype_bind"): "select top 1 type from Data where digest = ?;",
        },
    }
    oracle = {
        "ddl": [
            'create table Usr (usr_id number(10) primary key, name varchar2(50) not null unique)',
            'create table Grp (grp_id number(10) primary key, name varchar2(50) not null unique)',
            'create table Type (name varchar2(100) primary key)',
            'create table Data (digest char(32) primary key, "SIZE" number(19) not null, '
            'type varchar2(100), content clob not null)',
            'create table Meta (path varchar2(1000) primary key, digest char(32) not null, "SIZE" number(19), '
            'type varchar2(100), perm varchar2(12), usr number(10), grp number(10), time number(19), '
            'compression number(10,2))',
            'create table Tag (name varchar2(100) primary key)',
            'create table DataTag (data char(32) not null, tag varchar2(100) not null, primary key (data, tag))',
        ],
        "S": '"SIZE"', "T": "time",
        "queries": {
            ("index", "sql_db_version"): "select banner from v$version",
            ("overview", "sql_data_size_sum"): 'select sum("SIZE") from Data',
            ("overview", "sql_meta_size_sum"): 'select sum("SIZE") from Meta',
            ("browse", "sql_browseview_bind"):
                'select digest, path, "SIZE", type, perm, usr, grp, time, compression from Meta '
                "where path like ? order by path fetch first ? rows only",
            ("gallery", "sql_gallery_bind"):
                "select digest, path, type from Meta where (type like 'image/%' or type like 'video/%' "
                "or type like 'audio/%') and path like ? order by path fetch first ? rows only",
            ("data", "sql_tag_insert_unique_bind"):
                "merge into Tag t using (select ? as name from dual) s on (t.name = s.name) "
                "when not matched then insert (name) values (s.name)",
            ("data", "sql_datatag_insert_unique_bind"):
                "merge into DataTag t using (select ? as data, ? as tag from dual) s "
                "on (t.data = s.data and t.tag = s.tag) "
                "when not matched then insert (data, tag) values (s.data, s.tag)",
            ("raw", "sql_contenttype_bind"): "select type from Data where digest = ? fetch first 1 rows only",
        },
    }
    firebird = {
        "ddl": [
            "create table Usr (uid integer primary key, name varchar(50) not null unique)",
            "create table Grp (gid integer primary key, name varchar(50) not null unique)",
            "create table Type (name varchar(100) primary key)",
            "create table Data (digest char(32) primary key, size bigint not null, "
            "type varchar(100), content blob sub_type text character set utf8 not null)",
            'create table Meta (path varchar(400) primary key, digest char(32) not null, size bigint, '
            'type varchar(100), perm varchar(12), usr integer, grp integer, "TIME" bigint, '
            'compression decimal(10,2))',
            "create table Tag (name varchar(100) primary key)",
            "create table DataTag (data char(32) not null, tag varchar(100) not null, primary key (data, tag))",
        ],
        "S": "size", "T": '"TIME"',
        "queries": {
            ("index", "sql_db_version"):
                "select rdb$get_context('SYSTEM', 'ENGINE_VERSION') from rdb$database",
            ("overview", "sql_data_contentsize_sum"): "select sum(char_length(content)) from Data",
            ("overview", "sql_meta_contentsize_sum"):
                "select sum(char_length(d.content)) from Data d join Meta m on d.digest = m.digest",
            ("browse", "sql_browseview_bind"):
                'select digest, path, size, type, perm, usr, grp, "TIME", compression from Meta '
                "where path like ? order by path fetch first ? rows only",
            ("gallery", "sql_gallery_bind"):
                "select digest, path, type from Meta where (type like 'image/%' or type like 'video/%' "
                "or type like 'audio/%') and path like ? order by path fetch first ? rows only",
            ("data", "sql_tag_insert_unique_bind"):
                "update or insert into Tag (name) values (?) matching (name)",
            ("data", "sql_datatag_insert_unique_bind"):
                "update or insert into DataTag (data, tag) values (?, ?) matching (data, tag)",
            ("raw", "sql_contenttype_bind"): "select type from Data where digest = ? fetch first 1 rows only",
        },
    }
    sqlite = {
        "ddl": pg["ddl"], "S": "size", "T": "time",
        "queries": {
            ("index", "sql_db_version"): "select sqlite_version();",
            ("data", "sql_tag_insert_unique_bind"): "insert or ignore into Tag (name) values (?);",
            ("data", "sql_datatag_insert_unique_bind"): "insert or ignore into DataTag (data, tag) values (?, ?);",
        },
    }
    return {"MARIADB": mysql, "MYSQL": mysql, "POSTGRES": pg, "MSSQL": mssql,
            "ORACLE": oracle, "FIREBIRD": firebird, "SQLITE": sqlite}


DIALEKTE = _dialekte()
AKTIV = [k for k in DIALEKTE if os.environ.get(f"DURCHBLICK_ECHT_{k}")]

pytestmark = pytest.mark.skipif(not AKTIV, reason="keine echte Datenbank konfiguriert (DURCHBLICK_ECHT_*)")


def _cfg_fuer(key: str) -> dict:
    dsn, user, password = os.environ[f"DURCHBLICK_ECHT_{key}"].split("|", 2)
    cfg = yaml.safe_load((ROOT / "durchblick.conf.yml").read_text(encoding="utf-8"))
    cfg["db"] = {"dsn": dsn, "user": user, "pass": password}
    for (section, name), sql in DIALEKTE[key]["queries"].items():
        cfg[section][name] = sql
    return cfg


def _verbinden(cfg: dict, warten: int = 300):
    """Container brauchen beim Start etwas Zeit (Oracle bis zu einigen Minuten)."""
    p = db.parse_dsn(cfg["db"]["dsn"])
    if p["driver"] == "sqlite":
        Path(p["database"]).touch()
    ende = time.time() + warten
    while True:
        try:
            return db.connect(cfg)
        except (TypeError, AttributeError, SyntaxError, RuntimeError, ValueError):
            raise  # Fehler im Programm oder fehlendes Modul: warten hilft nicht
        except Exception:
            if time.time() > ende:
                raise
            time.sleep(5)


def _dateien():
    files = helpers.sample_files()
    g = ("gamer", 999, "admin_L", 99, "0o100770")
    files.append(("/opt/frigg/Files/gamer/ümlaute/Grüsse aus Zürich.txt", "Grüezi mitenand ✓".encode(), "text/plain", *g))
    files.append(("/opt/frigg/Files/gamer/gross/rauschen.bin", GROSS, "application/octet-stream", *g))
    return files


def _befuellen(key: str, conn_drv):
    d = DIALEKTE[key]
    for tabelle in ("DataTag", "Tag", "Meta", "Data", "Type", "Usr", "Grp"):
        try:
            db.run_query(f"drop table {tabelle}", conn_drv=conn_drv)
        except Exception:
            pass
    for stmt in d["ddl"]:
        db.run_query(stmt, conn_drv=conn_drv)
    import csv
    import io
    csv.field_size_limit(10_000_000)  # grosser Inhalt sprengt die Standardgrenze
    gesehen = {"usr": set(), "grp": set(), "type": set(), "data": set()}
    for row in csv.DictReader(io.StringIO(helpers.make_csv(_dateien()))):
        uid, gid = int(row["uid"]), int(row["gid"])
        if uid not in gesehen["usr"]:
            db.run_query("insert into Usr values (?, ?)", [uid, row["user"]], conn_drv)
            gesehen["usr"].add(uid)
        if gid not in gesehen["grp"]:
            db.run_query("insert into Grp values (?, ?)", [gid, row["group"]], conn_drv)
            gesehen["grp"].add(gid)
        if row["type"] not in gesehen["type"]:
            db.run_query("insert into Type (name) values (?)", [row["type"]], conn_drv)
            gesehen["type"].add(row["type"])
        if row["hash"] not in gesehen["data"]:
            db.run_query(f"insert into Data (digest, {d['S']}, type, content) values (?, ?, ?, ?)",
                         [row["hash"], int(row["size"]), row["type"], row["encoded_data"]], conn_drv)
            gesehen["data"].add(row["hash"])
        db.run_query(f"insert into Meta (path, digest, {d['S']}, type, perm, usr, grp, {d['T']}, compression) "
                     "values (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                     [row["path"], row["hash"], int(row["size"]), row["type"], row["mode"], uid, gid,
                      int(row["time"]), float(row["compression_ratio"])], conn_drv)


@pytest.fixture(params=AKTIV)
def echt(request, tmp_path, monkeypatch):
    key = request.param
    cfg = _cfg_fuer(key)
    conn_drv = _verbinden(cfg)
    try:
        _befuellen(key, conn_drv)
    finally:
        conn_drv[0].close()
    cfg_path = tmp_path / "durchblick.conf.yml"
    cfg_path.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    monkeypatch.setenv("DURCHBLICK_CONFIG", str(cfg_path))
    monkeypatch.delenv(db.PASS_ENV, raising=False)
    from fastapi.testclient import TestClient
    import durchblick_web
    return key, cfg, TestClient(durchblick_web.app, base_url="http://127.0.0.1:3000")


def test_alle_queries_ok(echt):
    _, cfg, _ = echt
    bad = [r for r in db.check_queries(cfg) if r[2] not in ("OK", "übersprungen", "Leer")]
    assert not bad, bad


def test_startseite_und_uebersicht(echt):
    key, _, client = echt
    s = client.get("/api/status").json()
    assert s["connected"], s
    assert s["author"] == "Anna Beispiel, Klasse INF2a"
    assert s["db_version"] and s["db_version"] != "😓"
    o = client.get("/api/overview").json()
    assert not o["errors"], o["errors"]
    assert o["values"]["meta_count"] == len(_dateien())
    assert o["values"]["data_count"] == len(_dateien()) - 1  # zwei Pfade teilen denselben Inhalt
    assert o["values"]["data_length"] > 250_000              # grosser Inhalt vollständig gespeichert


def test_browser_galerie_und_umlaute(echt):
    _, _, client = echt
    b = client.get("/api/browse", params={"pattern": "%Zürich%", "limit": 5}).json()
    assert not b.get("error"), b
    assert "digest" in [c.lower() for c in b["columns"]]
    assert len(b["rows"]) == 1 and any("Grüsse aus Zürich.txt" in str(v) for v in b["rows"][0])
    b = client.get("/api/browse", params={"pattern": "%", "limit": 3}).json()
    assert len(b["rows"]) == 3, "Begrenzung der Zeilen greift nicht"
    g = client.get("/api/gallery").json()
    assert not g.get("error"), g
    typen = {it["type"].split("/")[0] for it in g["items"]}
    assert {"image", "video", "audio"} <= typen


def test_inhalt_gross_und_umlaute(echt):
    _, _, client = echt
    import hashlib
    for inhalt in (GROSS, "Grüezi mitenand ✓".encode()):
        digest = hashlib.md5(inhalt).hexdigest()
        d = client.get(f"/api/data/{digest}").json()
        assert not d.get("error"), d
        r = client.get(f"/api/raw/{digest}")
        assert r.status_code == 200
        assert r.content == inhalt, f"Inhalt verändert ({len(r.content)} statt {len(inhalt)} Bytes)"


def test_tags_ohne_duplikate(echt):
    _, _, client = echt
    import hashlib
    digest = hashlib.md5(helpers.PNG_1PX).hexdigest()
    headers = {"X-Durchblick": "1", "Origin": "http://127.0.0.1:3000"}
    for _ in range(2):
        r = client.post("/api/settag", json={"digest": digest, "tag": "Legendär"}, headers=headers)
        assert r.status_code == 200 and not r.json().get("error"), r.text
    assert client.get("/api/tags").json()["tags"].count("Legendär") == 1
    pfade = client.get("/api/tag/Legendär").json()["paths"]
    assert len(pfade) == 2  # Original und Kopie haben denselben Inhalt
