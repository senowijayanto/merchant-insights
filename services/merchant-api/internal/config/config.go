package config

import (
	"errors"
	"fmt"
	"net"
	"net/url"
	"os"
)

type Config struct {
	HTTPAddr     string
	DatabaseURL  string
	PostgresAddr string // host:port parsed from DatabaseURL
	RedisAddr    string
}

func Load() (Config, error) {
	cfg := Config{
		HTTPAddr:    getenv("HTTP_ADDR", ":8080"),
		DatabaseURL: os.Getenv("DATABASE_URL"),
		RedisAddr:   getenv("REDIS_ADDR", "localhost:6379"),
	}
	if cfg.DatabaseURL == "" {
		return Config{}, errors.New("DATABASE_URL is required")
	}

	u, err := url.Parse(cfg.DatabaseURL)
	if err != nil {
		return Config{}, fmt.Errorf("parse DATABASE_URL: %w", err)
	}
	port := u.Port()
	if port == "" {
		port = "5432"
	}
	cfg.PostgresAddr = net.JoinHostPort(u.Hostname(), port)
	return cfg, nil
}

func getenv(key, fallback string) string {
	if v := os.Getenv(key); v != "" {
		return v
	}
	return fallback
}
