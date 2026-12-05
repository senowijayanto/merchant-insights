package main

import (
	"context"
	"errors"
	"log/slog"
	"net"
	"net/http"
	"os"
	"os/signal"
	"syscall"
	"time"

	"github.com/merchant-insights/merchant-api/internal/config"
	"github.com/merchant-insights/merchant-api/internal/httpapi"
)

func main() {
	logger := slog.New(slog.NewJSONHandler(os.Stdout, nil))
	if err := run(logger); err != nil {
		logger.Error("server stopped", "err", err)
		os.Exit(1)
	}
}

func run(logger *slog.Logger) error {
	cfg, err := config.Load()
	if err != nil {
		return err
	}

	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt, syscall.SIGTERM)
	defer stop()

	// TODO(minggu 1): ganti tcpPinger dengan koneksi sungguhan:
	//   go get github.com/jackc/pgx/v5 github.com/redis/go-redis/v9
	//   db, _ := pgxpool.New(ctx, cfg.DatabaseURL)       -> "postgres": db
	//   rdb := redis.NewClient(&redis.Options{Addr: ...}) -> PingerFunc(func(ctx) error { return rdb.Ping(ctx).Err() })
	deps := map[string]httpapi.Pinger{
		"postgres": tcpPinger(cfg.PostgresAddr),
		"redis":    tcpPinger(cfg.RedisAddr),
	}

	srv := &http.Server{
		Addr:              cfg.HTTPAddr,
		Handler:           httpapi.NewRouter(logger, deps),
		ReadHeaderTimeout: 5 * time.Second,
	}

	errCh := make(chan error, 1)
	go func() {
		logger.Info("merchant-api listening", "addr", cfg.HTTPAddr)
		if err := srv.ListenAndServe(); err != nil && !errors.Is(err, http.ErrServerClosed) {
			errCh <- err
		}
		close(errCh)
	}()

	select {
	case err := <-errCh:
		return err
	case <-ctx.Done():
	}

	logger.Info("shutting down")
	shutdownCtx, cancel := context.WithTimeout(context.Background(), 10*time.Second)
	defer cancel()
	return srv.Shutdown(shutdownCtx)
}

// tcpPinger checks that a TCP port accepts connections. Temporary until real clients are wired.
func tcpPinger(addr string) httpapi.Pinger {
	return httpapi.PingerFunc(func(ctx context.Context) error {
		var d net.Dialer
		conn, err := d.DialContext(ctx, "tcp", addr)
		if err != nil {
			return err
		}
		return conn.Close()
	})
}
