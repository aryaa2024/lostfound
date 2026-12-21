# Cara Demo Aplikasi Lost & Found Kampus

## Link
- **Web (untuk demo):** https://lostfound-kampus.pages.dev
- **Repo GitHub:** https://github.com/aryaa2024/lostfound

## Persiapan sebelum demo
- Buka link web di browser.
- Siapkan **2 browser** (atau 1 normal + 1 *incognito*) untuk simulasi 2 pengguna (pelapor & pengklaim).
- Siapkan contoh akun:
  - **Akun A (pelapor):** Nama `Rina` | Email `rina@mail.com` | Password `123456`
  - **Akun B (pengklaim):** Nama `Budi` | Email `budi@mail.com` | Password `123456`
- Jika tampilan terlihat lama/cached, tekan **Ctrl+F5**.

> Catatan: web sudah berisi contoh laporan per kategori (Dompet & Kartu, Elektronik, Kunci, Tas & Pakaian, Lainnya) supaya tidak kosong.

---

## Alur demo (±5–7 menit)

### 1) Pembukaan (30 detik)
**Yang dijelaskan:**
> "Kami membuat aplikasi web *Lost & Found Kampus*. Fungsinya membantu mahasiswa melaporkan barang hilang atau barang ditemukan di lingkungan kampus, lalu mempertemukan pelapor dengan orang yang menemukan/mengklaim barang."

Tunjukkan halaman utama (Beranda).

### 2) Tunjukkan Beranda (daftar + cari/filter)
- Tunjukkan daftar laporan yang sudah ada (contoh data per kategori).
- Jelaskan isi kartu: nama barang, kategori, lokasi, tanggal, status (**Hilang/Ditemukan/Selesai**).
- Demo **Cari/Filter**:
  1. Ketik kata kunci (contoh: `dompet`) di kolom cari.
  2. Pilih filter *Jenis* / *Kategori* (opsional).
  3. Klik **Cari** → tunjukkan hasil berubah.
- Klik **Lihat detail** pada salah satu laporan, lalu kembali ke Beranda.

**Yang dijelaskan:** "Pengguna bisa mencari laporan berdasarkan kata kunci, jenis, atau kategori."

### 3) Daftar akun (Akun A)
- Klik menu **Daftar**.
- Isi: Nama `Rina`, Email `rina@mail.com`, Kata sandi `123456`.
- Klik **Daftar**.
- Tunjukkan pesan sukses: *"Akun berhasil dibuat. Silakan masuk."*

**Yang dijelaskan:** "Pengguna perlu daftar akun untuk bisa membuat laporan."

### 4) Masuk (Login)
- Klik menu **Masuk**.
- Isi email/password Akun A → klik **Masuk**.
- Tunjukkan menu berubah (muncul **Keluar**, tombol Masuk/Daftar hilang).

### 5) Buat laporan barang hilang
- Klik **Lapor barang**.
- Isi form contoh:
  - Jenis laporan: **Saya kehilangan barang**
  - Nama barang: `Dompet hitam`
  - Kategori: `Dompet & Kartu`
  - Lokasi: `Perpustakaan lantai 2`
  - Tanggal: *(pilih tanggal hari ini)*
  - Deskripsi: `Dompet hitam berisi KTM atas nama Rina`
- Klik **Kirim laporan** → tunjukkan pesan sukses.
- Kembali ke **Beranda** → tunjukkan laporan "Dompet hitam" muncul.

**Yang dijelaskan:** "Laporan barang hilang/ditemukan bisa dibuat dengan detail kategori, lokasi, tanggal, dan deskripsi."

### 6) Lihat detail laporan (sebagai pemilik)
- Klik **Lihat detail** pada laporan "Dompet hitam".
- Tunjukkan info laporan dan status.
- Tunjukkan bahwa pemilik punya tombol **Tandai selesai** (dan bisa melihat klaim masuk).

### 7) Simulasi pengguna lain mengklaim (Akun B)
Gunakan browser incognito/perangkat lain:

- Buka https://lostfound-kampus.pages.dev
- **Daftar** Akun B (`Budi`, `budi@mail.com`, `123456`) lalu **Masuk**.
- Cari `Dompet hitam` → klik **Lihat detail**.
- Isi pesan klaim: `Saya menemukan dompet hitam, ada KTM atas nama Rina. Bisa ambil di pos satpam.`
- Klik **Kirim klaim** → tunjukkan pesan *"Klaim terkirim ke pelapor"*.

**Yang dijelaskan:** "Pengguna lain bisa mengklaim laporan dengan menjelaskan ciri barang sebagai bukti."

### 8) Pemilik melihat klaim & menandai selesai
- Kembali ke browser Akun A (Rina).
- Buka detail laporan "Dompet hitam".
- Tunjukkan klaim dari **Budi** muncul.
- Klik **Tandai selesai** → tunjukkan status berubah menjadi **Selesai**.

**Yang dijelaskan:** "Pemilik laporan bisa memverifikasi klaim lalu menandai laporan sebagai selesai."

### 9) Penutup
**Yang dijelaskan:**
> "Jadi alurnya: daftar/masuk → lapor barang hilang/ditemukan → pengguna lain bisa mencari dan mengirim klaim → pemilik memverifikasi lalu menandai selesai. Data disimpan di database sehingga bisa diakses/tersinkron antar perangkat."

(Opsional) Tunjukkan repo GitHub sebagai bukti source code: https://github.com/aryaa2024/lostfound

---

## Fitur yang bisa disebutkan
- Registrasi & login akun.
- Buat laporan barang **hilang** atau **ditemukan**.
- Kategori: Dompet & Kartu, Elektronik, Kunci, Tas & Pakaian, Lainnya.
- Cari & filter laporan (kata kunci, jenis, kategori).
- Lihat detail laporan.
- Kirim klaim barang (dengan pesan bukti/ciri).
- Pemilik melihat klaim masuk & menandai laporan **Selesai**.
- Validasi: field wajib, format email, password min. 6 karakter, tanggal tidak boleh masa depan, tidak bisa klaim laporan sendiri, pesan klaim min. 10 karakter.
- Data tersinkron antar perangkat (Cloudflare Pages + D1).

## Antisipasi pertanyaan
- **"Kalau beda perangkat bisa lihat datanya?"** → Bisa. Data disimpan di database (Cloudflare D1), jadi tersinkron antar perangkat.
- **"Datanya disimpan di mana?"** → Di Cloudflare D1 melalui Pages Functions (`/api`). Versi Node.js asli (`server.js`) juga tersedia di repo.
- **"Kenapa ada data contoh?"** → Ada seed contoh per kategori agar tampilan tidak kosong saat demo.
- **"Kenapa akses pertama kadang lambat?"** → Bisa terjadi pada layanan gratis (cold start/propagasi), setelah itu normal.
