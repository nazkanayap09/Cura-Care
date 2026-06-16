# ⚡ QUICK START GUIDE - Cura & Care School

Panduan cepat untuk menjalankan aplikasi dalam 5 menit!

## 🚀 Setup (2 Menit)

### Step 1: Buka Terminal di VS Code
```bash
# Pastikan Anda di folder: c:\sarpras\cura_care_school
cd c:\sarpras\cura_care_school
```

### Step 2: Setup Virtual Environment
```bash
# Buat venv (Windows)
python -m venv venv
```

**Aktifkan venv sesuai terminal Anda:**

**💻 Jika menggunakan CMD (Command Prompt):**
```bash
venv\Scripts\activate
```

**💜 Jika menggunakan PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Jika dapat error "execution policy" di PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

**Ciri berhasil:** Akan ada `(venv)` di awal command prompt

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Akan install:**
- Flask 3.0.0 (compatible dengan Python 3.12+)
- Werkzeug 3.0.0

### Step 4: Run Aplikasi
```bash
python app.py
```

**Expected Output:**
```
============================================================
🐢 CURA & CARE SCHOOL - Aplikasi Web Pengaduan Sarpras
============================================================
📍 Akses aplikasi di: http://localhost:5000
...
```

### Step 5: Buka di Browser
Klik link atau ketik: **http://localhost:5000**

---

## 🔐 Login dengan Akun Demo

### Super Admin
- **Username:** `super_admin`
- **Password:** `admin123`
- **Akses:** Semua menu + manage admin

### Admin (Petugas Sarpras)
- **Username:** `admin`
- **Password:** `admin123`
- **Akses:** Kelola laporan + manage tips

### Siswa 1
- **Username:** `aldi_wijaya`
- **Password:** `siswa123`
- **Akses:** Buat laporan + riwayat

### Siswa 2
- **Username:** `siti_nurhaliza`
- **Password:** `siswa123`
- **Akses:** Buat laporan + riwayat

---

## 🧪 Test Features (3 Menit)

### ✅ Test 1: Landing Page
1. **Jangan login** - tetap di halaman utama
2. Lihat grid kartu laporan
3. Baca tips & trik di bagian bawah
4. Lihat footer dengan info kontak

### ✅ Test 2: Login sebagai Siswa
1. Klik "Masuk" di pojok kanan atas
2. Login dengan: `aldi_wijaya` / `siswa123`
3. Akan otomatis redirect ke dashboard siswa

### ✅ Test 3: Buat Laporan
1. Di dashboard siswa, klik "📝 Form Lapor"
2. Isi form:
   - **Judul:** Lampu Koridor Mati
   - **Lokasi:** Koridor Lantai 3
   - **Detail:** Beberapa lampu sudah mati
   - **Foto:** Bisa skip atau upload gambar
3. Klik "✅ Kirim Laporan"
4. Akan redirect ke riwayat laporan

### ✅ Test 4: Cek di Landing Page
1. Logout (klik "Logout")
2. Kembali ke landing page
3. Lihat laporan baru Anda di grid (paling atas)
4. Status akan "Pending"

### ✅ Test 5: Login sebagai Admin
1. Klik "Masuk" lagi
2. Login dengan: `admin` / `admin123`
3. Akan otomatis redirect ke dashboard admin

### ✅ Test 6: Proses Laporan
1. Di dashboard admin, klik "📋 Kelola Laporan"
2. Cari laporan yang baru dibuat (status Pending)
3. Klik "Tanggapi & Edit →"
4. Ubah status dari "Pending" ke "Diproses"
5. Tulis tanggapan: "Sedang kami proses, teknisi akan datang hari ini"
6. Klik "✅ Simpan Perubahan"

### ✅ Test 7: Kelola Tips
1. Di dashboard admin, klik "💡 Kelola Tips & Trik"
2. Klik "➕ Tambah Tips Baru"
3. Isi:
   - **Judul:** Matikan Lampu Sebelum Pulang
   - **Isi:** Selalu matikan lampu saat meninggalkan ruangan
   - **Ikon:** 💡 (default)
4. Klik "✅ Simpan Tips"
5. Kembali ke landing page, tips baru akan tampil di bagian bawah!

### ✅ Test 8: Super Admin Features
1. Logout dan login dengan: `super_admin` / `admin123`
2. Klik "📊 Laporan Keseluruhan" → lihat semua laporan
3. Klik "👨‍💼 Kelola Admin" → lihat daftar admin
4. Klik "➕ Tambah Admin Baru" → buat admin baru

---

## 🐛 Quick Troubleshooting

### ❌ PowerShell "execution policy" error
Jika dapat error seperti `could not be loaded` atau `execution policy`:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```
Kemudian tekan `Y` untuk Yes.

**Atau gunakan CMD (Command Prompt) lebih mudah:**
```cmd
venv\Scripts\activate
```

### ❌ "Address already in use"
Port 5000 sudah dipakai:
```bash
# Cari process yang menggunakan port 5000
netstat -ano | findstr :5000

# Kill process (ganti PID)
taskkill /PID <PID> /F
```

### ❌ "ModuleNotFoundError: Flask"
```bash
pip install -r requirements.txt
```

### ❌ Database error
Hapus file database lama:
```bash
# Hapus: database/cura_care.db
# Jalankan lagi: python app.py
# Database akan otomatis dibuat ulang
```

### ❌ File upload tidak berfungsi
Pastikan folder `static/uploads/` ada

---

## 📂 File Structure Penting

```
cura_care_school/
├── app.py                    ← Backend Flask (edit di sini untuk routes baru)
├── requirements.txt          ← Dependencies
├── README.md                 ← Full documentation
├── database/
│   └── cura_care.db         ← Database (auto-generated)
├── templates/               ← HTML files (edit UI di sini)
│   ├── landing.html
│   ├── login.html
│   ├── dashboard_siswa.html
│   └── ... (14 template lainnya)
└── static/
    ├── css/
    │   └── style.css        ← Semua styling (tema hijau)
    ├── js/
    │   └── script.js        ← Vanilla JS utilities
    └── uploads/             ← Tempat file upload
```

---

## 🎨 File Mana yang Harus Diedit?

| Kebutuhan | File yang Diedit |
|-----------|-----------------|
| Ubah tampilan/styling | `static/css/style.css` |
| Tambah fungsi JavaScript | `static/js/script.js` |
| Ubah UI halaman | `templates/*.html` |
| Tambah route baru | `app.py` |
| Ubah database schema | `app.py` di function `init_db()` |
| Ubah warna tema | `static/css/style.css` `:root` |

---

## 💡 Prompting Copilot Template Cepat

Copy-paste template ini untuk Copilot:

```
"Saya bekerja dengan aplikasi Cura & Care School.

Backend: Flask + SQLite
Frontend: HTML5, CSS3 Pure, Vanilla JavaScript
Tema: Hijau Sage (kura-kura)

Saya ingin: [JELASKAN KEBUTUHAN]

Mohon bantu dengan:
1. [APA YANG HARUS DIBUAT]
2. [REQUIREMENT TAMBAHAN]

Gunakan kode yang sesuai dengan pattern yang sudah ada di aplikasi."
```

---

## 🎯 Next Steps

Setelah app berjalan, Anda bisa:

1. **Explore code** - Lihat struktur Flask dan template
2. **Customize theme** - Edit warna hijau ke warna favorit
3. **Add features** - Gunakan template Copilot untuk fitur baru
4. **Export data** - Buat fitur export PDF/Excel
5. **Deploy** - Siapkan untuk production (Heroku, PythonAnywhere, dll)

---

## ❓ Need Help?

1. Baca **README.md** untuk dokumentasi lengkap
2. Check **app.py** untuk routes dan logika
3. Lihat **templates/** untuk UI
4. Gunakan **Copilot** dengan template yang ada

---

**🐢 Selamat mencoba Cura & Care School! Semoga lancar!**

Questions? Use Copilot dengan template prompting yang tersedia di README.md
