package config

import "testing"

func TestLoadParsesPostgresAddr(t *testing.T) {
	t.Setenv("DATABASE_URL", "postgres://u:p@db.local:6543/merchant?sslmode=disable")
	cfg, err := Load()
	if err != nil {
		t.Fatal(err)
	}
	if cfg.PostgresAddr != "db.local:6543" {
		t.Fatalf("PostgresAddr = %q", cfg.PostgresAddr)
	}
}

func TestLoadRequiresDatabaseURL(t *testing.T) {
	t.Setenv("DATABASE_URL", "")
	if _, err := Load(); err == nil {
		t.Fatal("expected error when DATABASE_URL is empty")
	}
}
