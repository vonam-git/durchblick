"""Tests der gemeinsamen Datenbankfunktionen."""

import pytest

import durchblick_db as db
import helpers


def test_decode_payload_roundtrip():
    assert db.decode_payload(helpers.encode(b"hallo")) == b"hallo"
    assert db.decode_payload(helpers.encode(b"hallo").rstrip("=")) == b"hallo"


def test_parse_dsn():
    p = db.parse_dsn("DBI:mysql:database=m141;host=db;port=3307")
    assert p == {"driver": "mysql", "host": "db", "port": 3307, "database": "m141"}
    with pytest.raises(ValueError):
        db.parse_dsn("mysql://x")


def test_prepare_sql_placeholders():
    assert db.prepare_sql("select * from t where a like '%x' and b = ?", "mysql", True) == \
        "select * from t where a like '%%x' and b = %s"
    assert db.prepare_sql("select ?", "sqlite", True) == "select ?"


def test_is_write():
    assert db.is_write("  INSERT into x values (1)")
    assert not db.is_write("select 1")


def test_get_ui_sanitizes():
    ui = db.get_ui({"ui": {"titel": "x" * 500, "theme": "../../evil"}})
    assert len(ui["titel"]) == 120 and ui["theme"] == "standard"
    assert db.get_ui({})["theme"] == "standard"


def test_ui_and_app_not_queries():
    cfg = {"ui": {"sql_x": "select 1"}, "app": {"sql_y": "select 1"}, "a": {"sql_z": "select 1"}}
    assert list(db.iter_queries(cfg)) == [("a", "sql_z", "select 1")]


def test_local_config_preferred(tmp_path, monkeypatch):
    monkeypatch.delenv("DURCHBLICK_CONFIG", raising=False)
    monkeypatch.setattr(db, "DATA_DIR", tmp_path)
    (tmp_path / db.CONFIG_NAME).write_text("a: 1\n")
    assert db.config_path().name == db.CONFIG_NAME
    (tmp_path / db.LOCAL_CONFIG_NAME).write_text("a: 2\n")
    assert db.config_path().name == db.LOCAL_CONFIG_NAME


def test_password_from_env(monkeypatch):
    seen = {}

    class FakePymysql:
        @staticmethod
        def connect(**kw):
            seen.update(kw)
            return object()
    monkeypatch.setitem(__import__("sys").modules, "pymysql", FakePymysql)
    monkeypatch.setenv(db.PASS_ENV, "geheim")
    db.connect({"db": {"dsn": "DBI:mysql:database=x", "user": "u", "pass": "DBPASS"}})
    assert seen["password"] == "geheim"


def test_check_queries_all_ok(setup_db):
    cfg = db.get_config()
    results = db.check_queries(cfg)
    bad = [r for r in results if r[2] not in ("OK", "übersprungen", "Leer")]
    assert not bad, bad
    assert any(r[1] == "sql_gallery_bind" and r[2] == "OK" for r in results)


def test_yaml_error_message():
    with pytest.raises(db.ConfigError) as exc:
        db.parse_config_text("a: [1, 2")
    assert "Zeile" in str(exc.value)


def test_ensure_data_dir_installed(tmp_path, monkeypatch):
    """Installierte Version: Datenordner wird befüllt, eigene Dateien bleiben erhalten."""
    data = tmp_path / "Dokumente" / "Durchblick"
    monkeypatch.setattr(db, "DATA_DIR", data)
    db.ensure_data_dir()
    assert (data / db.CONFIG_NAME).is_file()
    assert (data / "theme" / "eigenes.css").is_file()
    assert (data / "docs" / "ANLEITUNG.md").is_file()
    (data / db.CONFIG_NAME).write_text("eigene: config\n", encoding="utf-8")
    (data / "theme" / "eigenes.css").write_text("/* mein css */", encoding="utf-8")
    db.ensure_data_dir()
    assert (data / db.CONFIG_NAME).read_text(encoding="utf-8") == "eigene: config\n"
    assert (data / "theme" / "eigenes.css").read_text(encoding="utf-8") == "/* mein css */"


def test_ensure_data_dir_dev_mode_noop(monkeypatch):
    monkeypatch.setattr(db, "DATA_DIR", db.APP_DIR)
    assert db.ensure_data_dir() == db.APP_DIR


# ---------------------------------------------------------------------------
# Weitere DBMS: SQL Server, Oracle, Firebird
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("dsn, erwartet", [
    ("DBI:MSSQL:database=m141;host=sql;port=1444",
     {"driver": "mssql", "host": "sql", "port": 1444, "database": "m141"}),
    ("DBI:sqlserver:database=m141;server=sql",
     {"driver": "mssql", "host": "sql", "port": 0, "database": "m141"}),
    ("DBI:Oracle:service=pdb_m141;host=ora;port=1522",
     {"driver": "oracle", "host": "ora", "port": 1522, "database": "", "service": "pdb_m141"}),
    ("DBI:Oracle:sid=FREE;host=ora",
     {"driver": "oracle", "host": "ora", "port": 0, "database": "", "sid": "FREE"}),
    ("DBI:Oracle://ora:1521/pdb_m141",
     {"driver": "oracle", "host": "localhost", "port": 0, "database": "//ora:1521/pdb_m141", "easy": True}),
    ("DBI:Firebird:db=/data/m141.fdb;host=fb",
     {"driver": "firebird", "host": "fb", "port": 0, "database": "/data/m141.fdb"}),
])
def test_parse_dsn_weitere(dsn, erwartet):
    assert db.parse_dsn(dsn) == erwartet


def test_parse_dsn_unbekannt_nennt_alle():
    with pytest.raises(ValueError, match="Oracle, Firebird"):
        db.parse_dsn("DBI:informix:database=x")


@pytest.mark.parametrize("drv, sql, erwartet", [
    ("mysql", "select * from t where p like '%?%' and a = ?",
     "select * from t where p like '%%?%%' and a = %s"),
    ("mssql", "select top (?) path from t where p like ?", "select top (%s) path from t where p like %s"),
    ("oracle", "select path from t where p like ? fetch first ? rows only;",
     "select path from t where p like :1 fetch first :2 rows only"),
    ("oracle", "select 'a?b', \"x?\" from dual where c = ?", "select 'a?b', \"x?\" from dual where c = :1"),
    ("oracle", "select 'it''s ?' from dual where c = ?", "select 'it''s ?' from dual where c = :1"),
    ("firebird", "select path from t where p like ? rows ?;", "select path from t where p like ? rows ?"),
    ("pg", "select 1 -- was ist 100%?\nwhere a = ?", "select 1 -- was ist 100%%?\nwhere a = %s"),
])
def test_prepare_sql_dialekte(drv, sql, erwartet):
    assert db.prepare_sql(sql, drv, True) == erwartet


def test_prepare_sql_ohne_parameter_unveraendert():
    assert db.prepare_sql("select '100%' from t;", "mysql", False) == "select '100%' from t;"
    assert db.prepare_sql("select 1 from dual;", "oracle", False) == "select 1 from dual"


def test_merge_ist_schreibend():
    assert db.is_write("MERGE into Tag t using (select 1 from dual) s on (1=1)")


class _FakeConn:
    def __init__(self):
        self.executed = []

    def cursor(self):
        conn = self

        class Cur:
            def execute(self, sql, params=None):
                conn.executed.append(sql)

            def close(self):
                pass
        return Cur()


class _FakeModul:
    """Nimmt connect(...)-Argumente entgegen und gibt eine Dummy-Verbindung zurück."""

    def __init__(self):
        self.seen = {}
        self.conn = _FakeConn()

    def connect(self, *args, **kw):
        self.seen.update(kw)
        return self.conn


def _mit_fake(monkeypatch, name):
    fake = _FakeModul()
    monkeypatch.setitem(__import__("sys").modules, name, fake)
    monkeypatch.delenv(db.PASS_ENV, raising=False)
    return fake


def test_connect_mssql(monkeypatch):
    fake = _mit_fake(monkeypatch, "pymssql")
    _, drv = db.connect({"db": {"dsn": "DBI:MSSQL:database=m141;host=sql", "user": "u", "pass": "p"}})
    assert drv == "mssql"
    assert fake.seen["server"] == "sql" and fake.seen["port"] == "1433"
    assert fake.seen["database"] == "m141" and fake.seen["password"] == "p"
    assert fake.conn.executed == ["SET TEXTSIZE 2147483647"]


def test_connect_oracle_service_sid_und_kurzform(monkeypatch):
    fake = _mit_fake(monkeypatch, "oracledb")

    class Defaults:
        fetch_lobs = True
    fake.defaults = Defaults()
    fake.makedsn = lambda host, port, sid=None: f"SID:{host}:{port}:{sid}"
    cfg = {"db": {"dsn": "DBI:Oracle:service=pdb_m141;host=ora", "user": "u", "pass": "p"}}
    _, drv = db.connect(cfg)
    assert drv == "oracle" and fake.seen["dsn"] == "ora:1521/pdb_m141"
    assert fake.defaults.fetch_lobs is False
    cfg["db"]["dsn"] = "DBI:Oracle:sid=FREE;host=ora;port=1600"
    db.connect(cfg)
    assert fake.seen["dsn"] == "SID:ora:1600:FREE"
    cfg["db"]["dsn"] = "DBI:Oracle://ora:1521/pdb_m141"
    db.connect(cfg)
    assert fake.seen["dsn"] == "ora:1521/pdb_m141"
    cfg["db"]["dsn"] = "DBI:Oracle:host=ora"
    with pytest.raises(ValueError, match="Dienstname"):
        db.connect(cfg)


def test_connect_firebird(monkeypatch):
    fake = _mit_fake(monkeypatch, "firebirdsql")
    db.connect({"db": {"dsn": "DBI:Firebird:database=/d/m.fdb;host=fb", "user": "SYSDBA", "pass": "p"}})
    assert fake.seen["database"] == "/d/m.fdb" and fake.seen["port"] == 3050
    assert fake.seen["charset"] == "UTF8"
    with pytest.raises(ValueError, match="Datenbankdatei"):
        db.connect({"db": {"dsn": "DBI:Firebird:host=fb", "user": "u", "pass": "p"}})


def test_fehlendes_modul_verstaendlich(monkeypatch):
    monkeypatch.setitem(__import__("sys").modules, "oracledb", None)
    with pytest.raises(RuntimeError, match="oracledb"):
        db.connect({"db": {"dsn": "DBI:Oracle:service=x;host=h", "user": "u", "pass": "p"}})


def test_run_query_spaltennamen_klein_bei_oracle():
    class Cur:
        description = [("DIGEST",), ("PATH",)]

        def execute(self, sql, params=None):
            self.sql, self.params = sql, params

        def fetchall(self):
            return [("abc", "/x")]

        def close(self):
            pass

    cur = Cur()

    class Conn:
        def cursor(self):
            return cur

        def commit(self):
            pass

    cols, rows = db.run_query("select digest, path from t where p like ?;", ["%"], (Conn(), "oracle"))
    assert cols == ["digest", "path"] and rows == [("abc", "/x")]
    assert cur.sql == "select digest, path from t where p like :1" and cur.params == ["%"]
