CREATE TABLE site (
    site_id TEXT PRIMARY KEY,
    country TEXT NOT NULL CHECK (length(country) = 2)
);

CREATE TABLE reading (
    site_id  TEXT      NOT NULL REFERENCES site (site_id),
    taken_at TIMESTAMP NOT NULL,
    temp_c   DOUBLE    CHECK (temp_c BETWEEN -90 AND 60),
    status   TEXT      NOT NULL CHECK (status IN ('ok', 'suspect')),
    UNIQUE (site_id, taken_at)
);
