ALTER TABLE logs ADD COLUMN stored INTEGER NOT NULL DEFAULT 0;
ALTER TABLE logs ADD COLUMN want INTEGER NOT NULL DEFAULT 0;
CREATE INDEX logs_hash ON logs(hash);
CREATE INDEX logs_stored ON logs(created) WHERE stored = 1;
CREATE INDEX logs_want ON logs(id) WHERE want = 1;
CREATE INDEX logs_chunks ON logs(created) WHERE chunks > 0;
CREATE INDEX reports_text ON reports(created) WHERE text <> '';
CREATE TABLE kv (k TEXT PRIMARY KEY, v TEXT NOT NULL);
CREATE TABLE quota (day TEXT, who TEXT, n INTEGER NOT NULL, bytes INTEGER NOT NULL, PRIMARY KEY (day, who));
