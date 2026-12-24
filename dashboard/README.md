# GSMG Live Agent Dashboard

Dashboard frontend untuk memantau proyek `mardll/gsmg-research-hub`.

## Fitur

- Membaca Issues dan Pull Requests dari GitHub REST API publik.
- Membaca 10 workflow run GitHub Actions terakhir.
- Memuat roster agen dan status workstream dari `agents.json`.
- Refresh otomatis setiap 5 menit dan tombol refresh manual.
- Menyimpan cache lokal browser untuk membantu saat API gagal.

## Status agen dan heartbeat

Agen adalah peran kerja, bukan otomatis proses AI yang berjalan sendiri. Worker independen hanya dianggap aktif apabila ia:
1. benar-benar berjalan sebagai proses/runner terpisah;
2. memperbarui statusnya setelah mengerjakan tugas; dan
3. menulis `worker_connected: true` serta `heartbeat_at` aktual dalam `agents.json`.

Heartbeat lebih tua dari 15 menit dianggap stale oleh UI. Jangan menulis waktu heartbeat palsu. Status awal di file ini adalah snapshot per 2026-12-24 dari pekerjaan yang benar-benar tercatat pada GitHub.

## Publikasi

Lihat `.github/workflows/deploy-dashboard.yml`. Setelah PR dashboard digabung ke `main`, aktifkan GitHub Pages:
`Settings → Pages → Build and deployment → Source → GitHub Actions`.

Alamat proyek yang diharapkan:
`https://mardll.github.io/gsmg-research-hub/`

## Privasi

Repository bersifat public. Jangan masukkan API token, secret, alamat pribadi, atau informasi sensitif ke file dashboard atau `agents.json`. Frontend hanya membaca endpoint GitHub publik dan tidak memerlukan token.
