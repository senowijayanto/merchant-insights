# AGENTS.md

Aturan untuk coding agent yang bekerja di repo ini. Setiap kali agent membuat kesalahan yang berulang, tambahkan satu aturan di sini.

## Umum
- Monorepo. Setiap service punya folder sendiri di `services/`; jangan import kode lintas service.
- Komunikasi antar service hanya lewat kontrak di `contracts/` (gRPC) atau REST yang terdokumentasi.
- Jangan pernah commit `.env` atau API key.

## Go (`services/merchant-api`, `services/event-pipeline`)
- Go 1.24, standard library `net/http` untuk routing.
- Jalankan `go vet ./...` dan `go test ./...` sebelum selesai.
- Error dibungkus dengan `fmt.Errorf("...: %w", err)`.

## Python (`services/ai-service`, `services/rag-indexer`)
- Kelola dependensi dengan `uv add`, jangan edit `uv.lock` manual.
- Type hints wajib; jalankan `uv run ruff check` dan `uv run pytest`.
- Konfigurasi lewat `pydantic-settings`, bukan `os.environ` langsung.
- Semua I/O (LLM, gRPC, database) memakai `async`.

## Kontrak
- Jangan ubah atau pakai ulang nomor field Protobuf; field yang dihapus masuk `reserved`.
- `buf lint` dan `buf breaking` harus lolos.
