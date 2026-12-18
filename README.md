# Lost & Found Kampus

Aplikasi web pelaporan barang hilang & ditemukan di kampus.

## Deploy ke Cloudflare Pages (disarankan)
Karena versi web ini bersifat statis (frontend), cara paling mudah:

1. Buka Cloudflare Dashboard > Workers & Pages > Create > Pages > Connect to Git.
2. Pilih repo `aryaa2024/lostfound`.
3. Set:
   - Framework preset: `None`
   - Build command: *(kosongkan)*
   - Build output directory: `public`
4. Deploy.

Atau via CLI (setelah `npx wrangler login`):
```bash
npx wrangler pages deploy public --project-name lostfound-kampus
```

## Jalankan lokal (versi Node/Express)
```bash
npm install
npm start
```
Lalu buka http://localhost:3000

Catatan: versi static (Cloudflare Pages) menyimpan data demo di localStorage browser. Versi Node/Express menyimpan data di `data.json`.
