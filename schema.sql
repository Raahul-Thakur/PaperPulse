CREATE TABLE IF NOT EXISTS papers (
  id VARCHAR PRIMARY KEY,
  external_id VARCHAR NULL,
  title VARCHAR(1024) NOT NULL,
  authors TEXT[] NOT NULL DEFAULT '{}',
  abstract TEXT NULL,
  full_text TEXT NULL,
  source VARCHAR(128) NOT NULL,
  url VARCHAR(2048) NOT NULL,
  publication_date TIMESTAMPTZ NOT NULL,
  tags TEXT[] NOT NULL DEFAULT '{}',
  summary JSONB NULL,
  content_hash VARCHAR(64) NOT NULL UNIQUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  CONSTRAINT uq_source_external_id UNIQUE (source, external_id),
  CONSTRAINT uq_source_url UNIQUE (source, url)
);

CREATE INDEX IF NOT EXISTS ix_papers_source ON papers(source);
CREATE INDEX IF NOT EXISTS ix_papers_publication_date ON papers(publication_date DESC);
CREATE INDEX IF NOT EXISTS ix_papers_tags ON papers USING GIN(tags);

CREATE TABLE IF NOT EXISTS subscribers (
  id VARCHAR PRIMARY KEY,
  email VARCHAR(320) NOT NULL UNIQUE,
  topics TEXT[] NOT NULL DEFAULT '{}',
  companies TEXT[] NOT NULL DEFAULT '{}',
  frequency VARCHAR(32) NOT NULL DEFAULT 'daily',
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  last_notified_at TIMESTAMPTZ NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS ix_subscribers_email ON subscribers(email);
