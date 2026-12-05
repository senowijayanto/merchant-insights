-- Skema awal. Dijalankan otomatis oleh container PostgreSQL saat volume masih kosong
-- (lihat deploy/docker-compose.yml). Minggu 1: pertimbangkan tool migrasi seperti goose atau golang-migrate.

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE merchants (
    id          BIGSERIAL PRIMARY KEY,
    name        TEXT        NOT NULL,
    city        TEXT        NOT NULL,
    category    TEXT        NOT NULL,          -- contoh: 'food', 'beverage'
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE menu_items (
    id           BIGSERIAL PRIMARY KEY,
    merchant_id  BIGINT      NOT NULL REFERENCES merchants(id),
    name         TEXT        NOT NULL,
    price_idr    BIGINT      NOT NULL CHECK (price_idr >= 0),
    is_available BOOLEAN     NOT NULL DEFAULT TRUE
);

CREATE TABLE transactions (
    id           BIGSERIAL PRIMARY KEY,
    merchant_id  BIGINT      NOT NULL REFERENCES merchants(id),
    total_idr    BIGINT      NOT NULL CHECK (total_idr >= 0),
    created_at   TIMESTAMPTZ NOT NULL
);

CREATE TABLE transaction_items (
    transaction_id BIGINT NOT NULL REFERENCES transactions(id),
    menu_item_id   BIGINT NOT NULL REFERENCES menu_items(id),
    quantity       INT    NOT NULL CHECK (quantity > 0),
    price_idr      BIGINT NOT NULL,
    PRIMARY KEY (transaction_id, menu_item_id)
);

-- Query utama: penjualan satu merchant dalam rentang waktu.
CREATE INDEX idx_transactions_merchant_time ON transactions (merchant_id, created_at);

-- Fase 3 (RAG): potongan dokumen panduan merchant beserta embedding-nya.
-- Dimensi 768 cocok untuk nomic-embed-text; sesuaikan dengan model embedding yang dipakai.
CREATE TABLE doc_chunks (
    id         BIGSERIAL PRIMARY KEY,
    source     TEXT   NOT NULL,
    content    TEXT   NOT NULL,
    embedding  vector(768)
);
