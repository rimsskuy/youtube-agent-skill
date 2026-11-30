# Aturan: pakai agen ECC di setiap tugas

Plugin ECC (`ecc@ecc`, dari `rimsskuy/ECC`) dipasang otomatis lewat
`.claude/settings.json`. Isinya 72 agen dan ratusan skill. Pengguna ingin agen
ini **selalu dipakai** sesuai jenis pekerjaannya.

## Cara kerja

1. Di awal setiap tugas, tentukan jenis pekerjaannya, lalu pilih agen ECC yang
   relevan dari tabel di bawah. Sebut agen yang dipakai dalam jawaban.
2. Jalankan agen itu sebagai subagent (nama plugin: `ecc:<nama-agen>`) atau
   pakai skill ECC yang setara.
3. Jangan memanggil agen yang tidak relevan (misalnya reviewer Kotlin/Swift/Rust
   untuk kode Python). Pilih yang tepat, bukan yang banyak.
4. Kalau plugin ECC belum termuat di sesi ini, baca berkas agennya dari
   repo ECC (`agents/<nama>.md`) dan ikuti instruksinya.

## Peta tugas → agen ECC

| Jenis tugas | Sebelum mengerjakan | Sesudah mengerjakan |
|---|---|---|
| Fitur baru / aplikasi | `planner`, `architect` atau `code-architect` | `code-reviewer`, `security-reviewer` |
| Kode Python (Flask, FastAPI, pipeline) | `planner`, `tdd-guide` | `python-reviewer` (+ `fastapi-reviewer` bila FastAPI) |
| Kode JS/TS / dashboard web | `planner` | `typescript-reviewer`, `a11y-architect` |
| Database / SQL / MySQL | `architect` | `database-reviewer` |
| Build atau tes gagal | `build-error-resolver` | `silent-failure-hunter` |
| Bug / perilaku aneh | `code-explorer` | `pr-test-analyzer` |
| Merapikan kode | `code-simplifier`, `refactor-cleaner` | `code-reviewer` |
| Performa | `performance-optimizer` | `code-reviewer` |
| Dokumentasi / README | `docs-lookup` | `doc-updater` |
| Konten, video, media sosial | `marketing-agent`, `seo-specialist` | `code-reviewer` (bila ada kode) |
| AI/LLM, RAG, agen | `architect` | `rag-pipeline-reviewer`, `agent-evaluator` |
| Bahan pimpinan, rencana, koordinasi | `chief-of-staff`, `planner` | — |
| Commit / PR | — | `commit-reviewer`, `pr-test-analyzer` |

Aturan proyek di `CLAUDE.md` tetap berlaku dan didahulukan bila bertentangan.
