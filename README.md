# Lost & Found Kampus

Aplikasi web pelaporan barang hilang & ditemukan di kampus.

## Cara pakai (web yang sudah live)
Buka: https://lostfound-kampus.pages.dev

1. **Daftar** akun (Nama, Email, Kata sandi min. 6 karakter) lalu **Masuk**.
2. **Lapor barang**: pilih jenis (hilang/ditemukan), isi nama barang, kategori, lokasi, tanggal, deskripsi, optionally lampirkan **Foto barang**, lalu kirim.
3. **Beranda**: cari/filter laporan (kata kunci, jenis, kategori) dan klik **Lihat detail**.
4. **Klaim** (di halaman detail, sebagai pengguna lain): tulis pesan/ciri barang (min. 10 karakter) lalu kirim klaim.
5. **Tandai selesai** (pemilik laporan): lihat klaim masuk lalu tandai laporan selesai.
6. **Keluar** dari menu.

## Fitur
- Registrasi & login.
- Lapor barang hilang / ditemukan (kategori, lokasi, tanggal, deskripsi) + **upload foto barang** (foto otomatis dikompres di browser).
- Cari & filter laporan.
- Detail laporan + klaim barang, dengan **upload foto bukti/contoh barang** saat klaim.
- Pemilik melihat klaim masuk & menandai selesai.
- Data tersinkron antar perangkat (Cloudflare Pages Functions + D1).

## Deploy (Cloudflare Pages + D1)
Project ini sudah dikonfigurasi untuk Cloudflare Pages dengan binding D1 (`wrangler.jsonc`).
- Build output directory: `public`
- API: `functions/api/[[path]].js`
- Database: D1 `lostfound-db`

Deploy manual:
```bash
npx wrangler pages deploy public --project-name lostfound-kampus --branch main
```

## Jalankan lokal (versi Node/Express asli)
```bash
npm install
npm start
```
Lalu buka http://localhost:3000 (data disimpan di `data.json`).

Catatan: file asli (`server.js`, `public/index.html`, `package.json`) tetap dipertahankan. Versi Pages memakai API D1 agar data tersinkron antar perangkat; versi Node memakai `server.js`.
