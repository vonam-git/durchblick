-- Testschema für die automatischen Tests, absichtlich KEINE Lösung:
-- nur die Tabellen und Spalten, die durchblick.conf.yml ohnehin abfragt, ohne Datentypen,
-- Schlüssel und Fremdschlüssel. Doppelte filtert der Test selbst (tests/helpers.py).
-- Tag und DataTag brauchen «unique», weil die Config Doppelte mit «insert ignore» überspringt.
CREATE TABLE Usr (uid, name);
CREATE TABLE Grp (gid, name);
CREATE TABLE Type (name);
CREATE TABLE Data (digest, size, type, content);
CREATE TABLE Meta (path, digest, size, type, perm, usr, grp, time, compression);
CREATE TABLE Tag (name UNIQUE);
CREATE TABLE DataTag (data, tag, UNIQUE (data, tag));
