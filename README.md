# Merchant Insights AI Assistant

Asisten AI untuk merchant: menjawab pertanyaan tentang penjualan (lewat data transaksi) dan panduan aplikasi (lewat RAG).
Proyek portofolio untuk roadmap Senior Backend + AI Engineer.

## Arsitektur

```
Merchant app ──REST──▶ merchant-api (Go) ──▶ PostgreSQL + Redis
      │                      ▲   │
      │ chat (SSE)      gRPC │   └─ event ──▶ event-pipeline (Go, Kafka/Redpanda)
      ▼                      │
 ai-service (Python, FastAPI + LangGraph) ──retrieval──▶ rag-indexer (pgvector)
```

| Service | Bahasa | Status |
| --- | --- | --- |
| `services/merchant-api` | Go | Skeleton: health check, koneksi PostgreSQL + Redis |
| `services/ai-service` | Python | Skeleton: health check, endpoint chat ke LLM (OpenAI-compatible) |
| `services/event-pipeline` | Go | Fase 5 |
| `services/rag-indexer` | Python | Fase 3 |
| `contracts/` | Protobuf | Draft `merchant/v1/merchant.proto` |

## Prasyarat

- OrbStack (atau Colima / Docker Desktop)
- Go 1.24+
- [uv](https://docs.astral.sh/uv/) (Python 3.12+)
- [buf](https://buf.build/docs/installation) (mulai Fase 2)

## Menjalankan

```bash
cp .env.example .env          # isi LLM_API_KEY
make up                       # PostgreSQL + Redis + kedua service
curl localhost:8080/healthz   # merchant-api
curl localhost:8000/healthz   # ai-service
```

Menjalankan service langsung (tanpa container) saat development:

```bash
make infra                    # hanya PostgreSQL + Redis
make run-api                  # merchant-api di :8080
make run-ai                   # ai-service di :8000
```

## Perintah lain

```bash
make test       # semua test Go + Python
make lint       # go vet + ruff + buf lint
make down       # hentikan semua container
```

## Struktur

```
contracts/        kontrak gRPC (Protobuf + buf)
services/         satu folder per service
deploy/           docker-compose (nanti: manifest Kubernetes)
docs/adr/         catatan keputusan arsitektur
evals/            dataset dan skrip evaluasi agent (Fase 4)
```
