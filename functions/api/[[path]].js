export async function onRequest(context) {
  const { request, env } = context;
  const url = new URL(request.url);
  const p = url.pathname.replace(/^\/api/, '') || '/';
  const method = request.method;
  const json = (data, status = 200) => new Response(JSON.stringify(data), { status, headers: { 'content-type': 'application/json' } });
  const err = (status, msg) => json({ error: msg }, status);
  const hash = async (pw) => { const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(pw)); return Array.from(new Uint8Array(b)).map(x => x.toString(16).padStart(2, '0')).join(''); };
  const readBody = async () => { try { return await request.json(); } catch { return {}; } };
  const auth = async () => { const t = (request.headers.get('authorization') || '').replace('Bearer ', ''); if (!t) return null; return await env.DB.prepare('SELECT id,name,email FROM users WHERE session_token=?').bind(t).first(); };

  try {
    await env.DB.batch([
      env.DB.prepare(`CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,email TEXT NOT NULL UNIQUE,pw TEXT NOT NULL,session_token TEXT,created_at TEXT NOT NULL DEFAULT (datetime('now')))`),
      env.DB.prepare(`CREATE TABLE IF NOT EXISTS items (id INTEGER PRIMARY KEY AUTOINCREMENT,type TEXT NOT NULL,title TEXT NOT NULL,category TEXT NOT NULL,location TEXT NOT NULL,date TEXT NOT NULL,description TEXT NOT NULL DEFAULT '',photo TEXT,owner INTEGER NOT NULL,ownerName TEXT NOT NULL,status TEXT NOT NULL DEFAULT 'terbuka',created_at TEXT NOT NULL DEFAULT (datetime('now')))`),
      env.DB.prepare(`CREATE TABLE IF NOT EXISTS claims (id INTEGER PRIMARY KEY AUTOINCREMENT,itemId INTEGER NOT NULL,"from" TEXT NOT NULL,message TEXT NOT NULL,photo TEXT,created_at TEXT NOT NULL DEFAULT (datetime('now')))`),
    ]);
    try { await env.DB.prepare(`ALTER TABLE users ADD COLUMN session_token TEXT`).run(); } catch (e) { /* sudah ada */ }
    try { await env.DB.prepare(`ALTER TABLE items ADD COLUMN photo TEXT`).run(); } catch (e) { /* sudah ada */ }
    try { await env.DB.prepare(`ALTER TABLE claims ADD COLUMN photo TEXT`).run(); } catch (e) { /* sudah ada */ }

    // Seed contoh kehilangan tiap kategori (hanya jika DB masih kosong)
    const seedCount = await env.DB.prepare('SELECT COUNT(*) as c FROM items').first();
    if (!seedCount || seedCount.c === 0) {
      const today = new Date().toISOString().slice(0, 10);
      const samples = [
        ['hilang', 'Dompet kulit coklat', 'Dompet & Kartu', 'Perpustakaan lantai 2', today, 'Berisi KTM dan kartu e-money. Ada inisial "AR" di bagian dalam.', 'Contoh Mahasiswa'],
        ['hilang', 'Charger laptop ASUS', 'Elektronik', 'Lab komputer lantai 3', today, 'Charger laptop ASUS warna hitam, kabel agak terkelupas dekat ujung.', 'Contoh Mahasiswa'],
        ['hilang', 'Kunci motor Honda', 'Kunci', 'Parkiran gedung B', today, 'Kunci motor Honda dengan gantungan biru logo kampus.', 'Contoh Mahasiswa'],
        ['hilang', 'Jaket hoodie abu-abu', 'Tas & Pakaian', 'Masjid kampus', today, 'Hoodie abu-abu ukuran L, tertinggal di rak sepatu.', 'Contoh Mahasiswa'],
        ['hilang', 'Tumbler hitam 500ml', 'Lainnya', 'Kantin pusat', today, 'Tumbler stainless hitam ukuran 500ml, ada stiker di tutupnya.', 'Contoh Mahasiswa'],
        ['ditemukan', 'Kartu mahasiswa (KTM)', 'Dompet & Kartu', 'Ruang kelas FTI-201', today, 'KTM ditemukan di bawah meja, bisa diklaim dengan menyebutkan nama.', 'Petugas Kampus'],
      ];
      for (const s of samples) {
        await env.DB.prepare('INSERT INTO items(type,title,category,location,date,description,owner,ownerName,status) VALUES(?,?,?,?,?,?,?,?,?)')
          .bind(s[0], s[1], s[2], s[3], s[4], s[5], 0, s[6], 'terbuka').run();
      }
    }

    if (p === '/health' && method === 'GET') return json({ status: 'ok' });

    if (p === '/register' && method === 'POST') {
      const { name, email, password } = await readBody();
      if (!name || !email || !password) return err(400, 'Nama, email, dan kata sandi wajib diisi');
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return err(400, 'Format email tidak valid');
      if (password.length < 6) return err(400, 'Kata sandi minimal 6 karakter');
      const exists = await env.DB.prepare('SELECT id FROM users WHERE email=?').bind(email.toLowerCase()).first();
      if (exists) return err(409, 'Email sudah terdaftar');
      await env.DB.prepare('INSERT INTO users(name,email,pw) VALUES(?,?,?)').bind(name, email.toLowerCase(), await hash(password)).run();
      return json({ ok: true }, 201);
    }

    if (p === '/login' && method === 'POST') {
      const { email, password } = await readBody();
      const u = await env.DB.prepare('SELECT id,name,email,pw FROM users WHERE email=?').bind((email || '').toLowerCase()).first();
      if (!u || u.pw !== await hash(password || '')) return err(401, 'Email atau kata sandi salah');
      const token = crypto.randomUUID().replace(/-/g, '') + crypto.randomUUID().replace(/-/g, '');
      await env.DB.prepare('UPDATE users SET session_token=? WHERE id=?').bind(token, u.id).run();
      return json({ token, name: u.name });
    }

    if (p === '/items' && method === 'GET') {
      const q = (url.searchParams.get('q') || '').toLowerCase();
      const type = url.searchParams.get('type') || '';
      const category = url.searchParams.get('category') || '';
      let sql = 'SELECT id,type,title,category,location,date,description,photo,owner,ownerName,status FROM items WHERE 1=1';
      const args = [];
      if (type) { sql += ' AND type=?'; args.push(type); }
      if (category) { sql += ' AND category=?'; args.push(category); }
      if (q) { sql += ' AND (lower(title) LIKE ? OR lower(description) LIKE ? OR lower(location) LIKE ?)'; const like = `%${q}%`; args.push(like, like, like); }
      sql += ' ORDER BY id DESC LIMIT 200';
      const { results } = await env.DB.prepare(sql).bind(...args).all();
      return json(results || []);
    }

    if (p === '/items' && method === 'POST') {
      const u = await auth(); if (!u) return err(401, 'Silakan masuk terlebih dahulu');
      const b = await readBody();
      if (!['hilang', 'ditemukan'].includes(b.type)) return err(400, 'Jenis laporan harus hilang atau ditemukan');
      if (!b.title || b.title.length > 100) return err(400, 'Nama barang wajib diisi (maksimal 100 karakter)');
      if (!b.category || !b.location || !b.date) return err(400, 'Kategori, lokasi, dan tanggal wajib diisi');
      if (new Date(b.date) > new Date()) return err(400, 'Tanggal tidak boleh di masa depan');
      const photo = typeof b.photo === 'string' && /^data:image\//.test(b.photo) && b.photo.length <= 900000 ? b.photo : null;
      const r = await env.DB.prepare('INSERT INTO items(type,title,category,location,date,description,photo,owner,ownerName,status) VALUES(?,?,?,?,?,?,?,?,?,?)')
        .bind(b.type, b.title, b.category, b.location, b.date, b.description || '', photo, u.id, u.name, 'terbuka').run();
      const id = r.meta && r.meta.last_row_id;
      const it = await env.DB.prepare('SELECT id,type,title,category,location,date,description,photo,owner,ownerName,status FROM items WHERE id=?').bind(id).first();
      return json(it, 201);
    }

    const mItem = p.match(/^\/items\/(\d+)$/);
    if (mItem && method === 'GET') {
      const it = await env.DB.prepare('SELECT id,type,title,category,location,date,description,photo,owner,ownerName,status FROM items WHERE id=?').bind(mItem[1]).first();
      if (!it) return err(404, 'Laporan tidak ditemukan');
      const u = await auth();
      let claims = undefined;
      if (u && u.id === it.owner) {
        const { results } = await env.DB.prepare('SELECT "from", message, photo FROM claims WHERE itemId=? ORDER BY id DESC').bind(it.id).all();
        claims = results || [];
      }
      return json({ ...it, claims });
    }

    const mClaim = p.match(/^\/items\/(\d+)\/claim$/);
    if (mClaim && method === 'POST') {
      const u = await auth(); if (!u) return err(401, 'Silakan masuk terlebih dahulu');
      const it = await env.DB.prepare('SELECT id,owner,status FROM items WHERE id=?').bind(mClaim[1]).first();
      if (!it) return err(404, 'Laporan tidak ditemukan');
      if (it.owner === u.id) return err(403, 'Anda tidak dapat mengklaim laporan sendiri');
      if (it.status === 'selesai') return err(400, 'Laporan ini sudah selesai');
      const b = await readBody(); const message = (b.message || '').trim();
      if (message.length < 10) return err(400, 'Pesan klaim minimal 10 karakter');
      const photo = typeof b.photo === 'string' && /^data:image\//.test(b.photo) && b.photo.length <= 900000 ? b.photo : null;
      await env.DB.prepare('INSERT INTO claims(itemId,"from",message,photo) VALUES(?,?,?,?)').bind(it.id, u.name, message, photo).run();
      return json({ ok: true }, 201);
    }

    const mRes = p.match(/^\/items\/(\d+)\/resolve$/);
    if (mRes && method === 'PATCH') {
      const u = await auth(); if (!u) return err(401, 'Silakan masuk terlebih dahulu');
      const it = await env.DB.prepare('SELECT id,owner,status FROM items WHERE id=?').bind(mRes[1]).first();
      if (!it) return err(404, 'Laporan tidak ditemukan');
      if (it.owner !== u.id) return err(403, 'Hanya pembuat laporan yang dapat menandai selesai');
      await env.DB.prepare("UPDATE items SET status='selesai' WHERE id=?").bind(it.id).run();
      const updated = await env.DB.prepare('SELECT id,type,title,category,location,date,description,photo,owner,ownerName,status FROM items WHERE id=?').bind(it.id).first();
      return json(updated);
    }

    return err(404, 'Not found');
  } catch (e) {
    return err(500, 'Server error: ' + (e && e.message ? e.message : String(e)));
  }
}