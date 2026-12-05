# ADR 0001: Monorepo dengan Go untuk bisnis inti dan Python untuk AI

- Status: diterima
- Tanggal: 2026-12-05

## Konteks

Proyek terdiri dari beberapa service dengan dua bahasa. Satu orang mengembangkannya, dan kontrak gRPC dipakai bersama oleh service Go dan Python.

## Keputusan

- Satu monorepo, satu folder per service di `services/`.
- Go untuk service bisnis (`merchant-api`, `event-pipeline`): performa, konkurensi, dan keahlian utama pengembang.
- Python untuk service AI (`ai-service`, `rag-indexer`): ekosistem LLM, LangGraph, dan RAG paling lengkap.
- Kontrak antar service di `contracts/` (Protobuf + buf), sebagai satu-satunya sumber kebenaran.
- ai-service tidak mengakses database transaksi langsung; data diambil lewat gRPC dari merchant-api.

## Konsekuensi

- (+) Perubahan kontrak dan implementasinya bisa masuk dalam satu pull request.
- (+) Batas kepemilikan data jelas; ai-service bisa diganti tanpa menyentuh skema database.
- (−) CI harus menangani dua toolchain.
- (−) Satu hop jaringan tambahan untuk setiap tool call agent.
