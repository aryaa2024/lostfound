const express=require('express'),fs=require('fs'),crypto=require('crypto');
const app=express(),DB='data.json',PORT=process.env.PORT||3000;
app.use(express.json({limit:'2mb'}));app.use(express.static('public'));
let db=fs.existsSync(DB)?JSON.parse(fs.readFileSync(DB)):{users:[],items:[],claims:[]};
const save=()=>fs.writeFileSync(DB,JSON.stringify(db));
const sessions={},hash=p=>crypto.createHash('sha256').update(p).digest('hex');
const err=(res,c,m)=>res.status(c).json({error:m});
const auth=(req,res,next)=>{const u=sessions[(req.headers.authorization||'').replace('Bearer ','')];
  if(!u)return err(res,401,'Silakan masuk terlebih dahulu');req.user=u;next()};

app.get('/api/health',(q,r)=>r.json({status:'ok'}));
// Fitur 1: Registrasi
app.post('/api/register',(req,res)=>{const{name,email,password}=req.body||{};
  if(!name||!email||!password)return err(res,400,'Nama, email, dan kata sandi wajib diisi');
  if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email))return err(res,400,'Format email tidak valid');
  if(password.length<6)return err(res,400,'Kata sandi minimal 6 karakter');
  if(db.users.some(u=>u.email===email.toLowerCase()))return err(res,409,'Email sudah terdaftar');
  db.users.push({id:Date.now(),name,email:email.toLowerCase(),pw:hash(password)});save();res.status(201).json({ok:true})});
// Fitur 2: Login
app.post('/api/login',(req,res)=>{const{email,password}=req.body||{};
  const u=db.users.find(x=>x.email===(email||'').toLowerCase()&&x.pw===hash(password||''));
  if(!u)return err(res,401,'Email atau kata sandi salah');
  const t=crypto.randomBytes(16).toString('hex');sessions[t]=u;res.json({token:t,name:u.name})});
// Fitur 3: Lapor barang
app.post('/api/items',auth,(req,res)=>{const b=req.body||{};
  if(!['hilang','ditemukan'].includes(b.type))return err(res,400,'Jenis laporan harus hilang atau ditemukan');
  if(!b.title||b.title.length>100)return err(res,400,'Nama barang wajib diisi (maksimal 100 karakter)');
  if(!b.category||!b.location||!b.date)return err(res,400,'Kategori, lokasi, dan tanggal wajib diisi');
  if(new Date(b.date)>new Date())return err(res,400,'Tanggal tidak boleh di masa depan');
  const photo=typeof b.photo==='string'&&/^data:image\//.test(b.photo)&&b.photo.length<=900000?b.photo:'';
  const it={id:Date.now(),type:b.type,title:b.title,category:b.category,location:b.location,date:b.date,
    description:b.description||'',photo,owner:req.user.id,ownerName:req.user.name,status:'terbuka'};
  db.items.unshift(it);save();res.status(201).json(it)});
// Fitur 4: Cari & filter
app.get('/api/items',(req,res)=>{const{q='',type='',category=''}=req.query,s=q.toLowerCase();
  res.json(db.items.filter(i=>(!type||i.type===type)&&(!category||i.category===category)&&
    (!s||(i.title+' '+i.description+' '+i.location).toLowerCase().includes(s))))});
app.get('/api/items/:id',(req,res)=>{const it=db.items.find(i=>i.id==req.params.id);
  if(!it)return err(res,404,'Laporan tidak ditemukan');
  const tok=(req.headers.authorization||'').replace('Bearer ','');
  const claims=sessions[tok]&&sessions[tok].id===it.owner?db.claims.filter(c=>c.itemId===it.id):undefined;
  res.json({...it,claims})});
// Fitur 5: Klaim barang
app.post('/api/items/:id/claim',auth,(req,res)=>{const it=db.items.find(i=>i.id==req.params.id);
  if(!it)return err(res,404,'Laporan tidak ditemukan');
  if(it.owner===req.user.id)return err(res,403,'Anda tidak dapat mengklaim laporan sendiri');
  if(it.status==='selesai')return err(res,400,'Laporan ini sudah selesai');
  const m=(req.body&&req.body.message)||'';
  if(m.length<10)return err(res,400,'Pesan klaim minimal 10 karakter');
  const photo=typeof req.body.photo==='string'&&/^data:image\//.test(req.body.photo)&&req.body.photo.length<=900000?req.body.photo:'';
  db.claims.push({itemId:it.id,from:req.user.name,message:m,photo});save();res.status(201).json({ok:true})});
// Fitur 6: Tandai selesai
app.patch('/api/items/:id/resolve',auth,(req,res)=>{const it=db.items.find(i=>i.id==req.params.id);
  if(!it)return err(res,404,'Laporan tidak ditemukan');
  if(it.owner!==req.user.id)return err(res,403,'Hanya pembuat laporan yang dapat menandai selesai');
  it.status='selesai';save();res.json(it)});
if(process.env.ALLOW_RESET==='1')app.post('/api/reset',(q,r)=>{db={users:[],items:[],claims:[]};save();r.json({ok:true})});
app.listen(PORT,()=>console.log('Lost & Found berjalan di http://localhost:'+PORT));
