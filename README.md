# 🐢 Cura & Care School - Sistem Pengaduan Sarana dan Prasarana

Aplikasi web modern untuk mengelola dan memproses pengaduan kerusakan fasilitas sekolah dengan sistem role-based yang komprehensif.

## 📋 Daftar Isi

- [Fitur Utama](#fitur-utama)
- [Teknologi yang Digunakan](#teknologi-yang-digunakan)
- [Struktur Proyek](#struktur-proyek)
- [Instalasi dan Setup](#instalasi-dan-setup)
- [Cara Menggunakan](#cara-menggunakan)
- [Akun Demo](#akun-demo)
- [Panduan Lengkap Fitur](#panduan-lengkap-fitur)
- [Step-by-Step Prompting VS Code Copilot](#step-by-step-prompting-vs-code-copilot)

---

## 🎯 Fitur Utama

### 1. **Landing Page (Publik)**
- ✅ Desain responsif dengan tema hijau sage kura-kura
- ✅ Tampilan grid kartu laporan terkini dari database
- ✅ Daftar tips & trik menjaga sarpras (dinamis dari database)
- ✅ Footer dengan informasi kontak dan media sosial
- ✅ Tombol login di pojok kanan atas

### 2. **Sistem Authentication**
- ✅ Login satu halaman untuk semua role
- ✅ Auto-redirect berdasarkan role (Siswa → Dashboard Siswa, Admin → Dashboard Admin, Super Admin → Dashboard Super Admin)
- ✅ Session management dan logout
- ✅ Password hashing untuk keamanan

### 3. **Dashboard Siswa**
- ✅ Form laporan kerusakan dengan file upload
- ✅ Riwayat laporan pribadi dengan status tracking
- ✅ Detail laporan dengan timeline dan tanggapan admin
- ✅ Statistik laporan berdasarkan status

### 4. **Dashboard Admin (Petugas Sarpras)**
- ✅ Kelola semua laporan siswa
- ✅ Ubah status laporan (Pending → Diproses → Selesai)
- ✅ Berikan tanggapan dan solusi untuk setiap laporan
- ✅ Kelola tips & trik dinamis
- ✅ Tambah/Hapus tips yang muncul di landing page

### 5. **Dashboard Super Admin**
- ✅ Lihat laporan keseluruhan dari seluruh sistem
- ✅ Kelola daftar admin/petugas sarpras
- ✅ Tambah/Hapus admin baru
- ✅ Statistik dan analisis keseluruhan

### 6. **Database SQLite**
- ✅ Tabel users (with role-based access)
- ✅ Tabel laporan (dengan file upload support)
- ✅ Tabel tips (dinamis untuk content management)
- ✅ Seed data awal untuk testing

---

## 💻 Teknologi yang Digunakan

| Komponen | Teknologi |
|----------|-----------|
| **Frontend** | HTML5, CSS3 Murni (NO Framework), Vanilla JavaScript |
| **Backend** | Python Flask 2.3.2 |
| **Database** | SQLite 3 (bawaan Python) |
| **Styling** | CSS Modern dengan Tema Hijau Sage |
| **Security** | Werkzeug Password Hashing |

---

## 📁 Struktur Proyek

```
cura_care_school/
├── app.py                              # Main Flask application
├── requirements.txt                    # Python dependencies
├── README.md                           # Dokumentasi ini
│
├── database/
│   └── cura_care.db                   # SQLite Database (auto-generated)
│
├── templates/                          # HTML Templates
│   ├── landing.html                    # Halaman utama publik
│   ├── login.html                      # Halaman login
│   ├── dashboard_siswa.html            # Dashboard siswa
│   ├── form_lapor.html                 # Form pengaduan
│   ├── riwayat_laporan.html            # Riwayat laporan siswa
│   ├── detail_laporan_siswa.html       # Detail laporan siswa
│   ├── dashboard_admin.html            # Dashboard admin
│   ├── kelola_laporan.html             # Kelola laporan admin
│   ├── detail_laporan_admin.html       # Detail + proses laporan
│   ├── kelola_tips.html                # Kelola tips admin
│   ├── tambah_tips.html                # Form tambah tips
│   ├── dashboard_super_admin.html      # Dashboard super admin
│   ├── laporan_keseluruhan.html        # Laporan lengkap super admin
│   ├── kelola_admin.html               # Kelola admin users
│   ├── tambah_admin.html               # Form tambah admin
│   ├── 404.html                        # Error page 404
│   └── 500.html                        # Error page 500
│
├── static/
│   ├── css/
│   │   └── style.css                   # Stylesheet utama (Modern, Responsive)
│   ├── js/
│   │   └── script.js                   # JavaScript vanilla (Utilities, Animations)
│   └── uploads/                        # Folder untuk file upload
│
└── DATABASE SCHEMA:
    ├── users (id, username, password, nama, role, email, created_at)
    ├── laporan (id, user_id, tanggal, judul, lokasi, detail, foto, status, tanggapan_admin)
    └── tips (id, judul_tips, isi_tips, ikon_atau_foto, tanggal_dibuat)
```

---

## 🚀 Instalasi dan Setup

### Prasyarat
- Python 3.8 atau lebih tinggi
- pip (Python package manager)
- VS Code dengan Python extension

### Langkah 1: Setup Virtual Environment

```bash
# Buka terminal di folder proyek
cd c:\sarpras\cura_care_school

# Buat virtual environment (Windows)
python -m venv venv

# Aktifkan virtual environment (Windows)
venv\Scripts\activate

# Atau di PowerShell
.\venv\Scripts\Activate.ps1
```

### Langkah 2: Install Dependencies

```bash
# Install Flask dan dependencies
pip install -r requirements.txt
```

### Langkah 3: Jalankan Aplikasi

```bash
# Jalankan Flask app
python app.py
```

**Output yang diharapkan:**
```
============================================================
🐢 CURA & CARE SCHOOL - Aplikasi Web Pengaduan Sarpras
============================================================
📍 Akses aplikasi di: http://localhost:5000

📝 Akun Contoh yang Tersedia:
  - Super Admin: super_admin / admin123
  - Admin:       admin / admin123
  - Siswa:       aldi_wijaya / siswa123
                 siti_nurhaliza / siswa123
============================================================
```

### Langkah 4: Buka di Browser

Akses aplikasi di: **http://localhost:5000**

---

## 📖 Cara Menggunakan

### Untuk Pengunjung/Publik:
1. Kunjungi landing page
2. Lihat laporan terkini dalam bentuk grid kartu
3. Baca tips & trik di bagian bawah
4. Klik "Masuk / Login" untuk mengakses fitur lebih lanjut

### Untuk Siswa:
1. Login dengan username: `aldi_wijaya` password: `siswa123`
2. Akan redirect ke Dashboard Siswa
3. Pilih "Form Lapor" untuk membuat pengaduan baru
4. Isi judul, lokasi, detail kronologi, dan upload foto bukti
5. Submit dan laporan akan tampil di landing page dengan status "Pending"
6. Monitor status laporan di "Riwayat Laporan"

### Untuk Admin (Petugas Sarpras):
1. Login dengan username: `admin` password: `admin123`
2. Akan redirect ke Dashboard Admin
3. Pilih "Kelola Laporan" untuk melihat semua laporan
4. Klik laporan → ubah status → berikan tanggapan
5. Pilih "Kelola Tips & Trik" untuk manage tips
6. Tambah tips baru yang langsung muncul di landing page

### Untuk Super Admin:
1. Login dengan username: `super_admin` password: `admin123`
2. Akan redirect ke Dashboard Super Admin
3. Lihat "Laporan Keseluruhan" untuk analisis semua data
4. Kelola admin di menu "Kelola Admin"
5. Tambah/hapus admin baru

---

## 👥 Akun Demo

| Role | Username | Password | Fungsi |
|------|----------|----------|--------|
| **Super Admin** | `super_admin` | `admin123` | Kelola sistem & admin |
| **Admin** | `admin` | `admin123` | Proses laporan & kelola tips |
| **Siswa 1** | `aldi_wijaya` | `siswa123` | Buat dan pantau laporan |
| **Siswa 2** | `siti_nurhaliza` | `siswa123` | Buat dan pantau laporan |

---

## 📋 Panduan Lengkap Fitur

### 🏠 Landing Page Features
```
┌─────────────────────────────────────┐
│  NAVBAR - Logo + Tombol Login       │
├─────────────────────────────────────┤
│  HERO - Sambutan & Deskripsi        │
├─────────────────────────────────────┤
│  LAPORAN TERKINI                    │
│  ├── Grid Kartu (6 laporan)        │
│  ├── Status Badge (Pending/Diproses/Selesai) │
│  └── Info Lengkap Per Kartu        │
├─────────────────────────────────────┤
│  TIPS & TRIK (Dinamis dari DB)     │
│  ├── Ikon/Emoji                    │
│  ├── Judul & Deskripsi             │
│  └── Tanggal dibuat                │
├─────────────────────────────────────┤
│  FOOTER - Contact + Social Media    │
└─────────────────────────────────────┘
```

### 📝 Form Laporan Siswa
- **Judul Kerusakan**: Nama singkat kerusakan
- **Lokasi**: Nama ruangan/area
- **Detail Kronologi**: Deskripsi lengkap masalah
- **Foto**: Upload bukti (PNG/JPG/GIF/WEBP)
- **Preview Foto**: Lihat hasil upload sebelum submit

### 💬 Proses Laporan Admin
```
Status Flow:
Pending (Baru) 
    ↓ Admin melihat
Diproses (Sedang ditangani)
    ↓ Admin memberikan update
Selesai (Perbaikan selesai)
    
+ Admin bisa memberikan tanggapan di setiap tahap
```

### 💡 Kelola Tips
- Tampil di landing page secara otomatis
- Bisa menggunakan emoji atau upload gambar
- Admin bisa menambah/menghapus kapan saja

---

## 📝 Step-by-Step Prompting VS Code Copilot

Jika Anda ingin melanjutkan development atau membuat fitur tambahan, berikut adalah panduan prompting yang baik untuk VS Code Copilot:

### **Prompting Template 1: Menambah Fitur Baru**
```
"Saya ingin menambahkan fitur [NAMA_FITUR] ke dalam aplikasi Cura & Care School.

Konteks:
- Framework: Flask (Python)
- Database: SQLite
- Frontend: HTML5, CSS3 Pure, Vanilla JavaScript

Requirement:
- [DESKRIPSI FITUR]
- [INPUT/OUTPUT YANG DIHARAPKAN]
- [DATABASE SCHEMA JIKA ADA]

Mohon buatkan:
1. Route Flask di app.py untuk fitur ini
2. Template HTML untuk UI
3. CSS styling yang sesuai dengan tema hijau sage
4. JavaScript vanilla jika ada interaktivitas

Pastikan kode mengikuti pattern yang sudah ada di aplikasi."
```

### **Prompting Template 2: Fix Bug/Error**
```
"Ada error di aplikasi Cura & Care School:

Error Message: [PESAN ERROR LENGKAP]
File: [NAMA FILE]
Line: [NOMOR BARIS]

Kode yang bermasalah:
[PASTE KODE DI SINI]

Konteks: Ini terjadi ketika [KAPAN ERROR TERJADI]

Mohon bantu:
1. Identifikasi akar masalahnya
2. Berikan solusi fix
3. Jelaskan best practice untuk menghindari error serupa di masa depan"
```

### **Prompting Template 3: Refactor/Improve Code**
```
"Saya ingin mengoptimalkan [BAGIAN KODE/FITUR] di aplikasi Cura & Care School.

Masalah Saat Ini:
- [ISSUE 1]
- [ISSUE 2]

Saya ingin hasil akhirnya:
- [REQUIREMENT 1]
- [REQUIREMENT 2]

Mohon refactor kode ini dengan best practices:
[PASTE KODE]

Berikan:
1. Kode yang sudah diperbaiki
2. Penjelasan perubahan yang dibuat
3. Keuntungan dari improvement ini"
```

### **Contoh Prompting Konkret:**

#### Contoh 1: Tambah Fitur Search
```
"Saya ingin menambahkan fitur SEARCH/PENCARIAN ke halaman 'Kelola Laporan' 
di aplikasi Cura & Care School.

Requirement:
- Search bisa mencari berdasarkan: judul laporan, nama siswa, lokasi
- Real-time search (tidak perlu submit button)
- Highlight hasil yang match
- Jika tidak ada hasil, tampilkan 'No results found'

Mohon buatkan:
1. Update route di app.py untuk search
2. Update template kelola_laporan.html dengan search input
3. JavaScript untuk real-time search tanpa page reload
4. CSS styling untuk search box dan hasil

Pastikan menggunakan Vanilla JS (no jQuery/framework)"
```

#### Contoh 2: Tambah Export ke PDF
```
"Saya ingin menambahkan fitur EXPORT LAPORAN KE PDF di dashboard admin.

Requirement:
- Tombol 'Export to PDF' di halaman 'Laporan Keseluruhan'
- PDF berisi: tabel semua laporan, statistik status, tanggal export
- Format: A4 Landscape
- Ada watermark logo kura-kura di background

Bisa gunakan library: reportlab atau pypdf

Mohon bantu:
1. Install package yang diperlukan
2. Buat route/function untuk generate PDF di app.py
3. Update template dengan tombol export
4. Contoh kode generate PDF dengan data database"
```

#### Contoh 3: Tambah Email Notification
```
"Saya ingin menambahkan notifikasi EMAIL ke aplikasi Cura & Care School.

Requirement:
- Kirim email ke siswa ketika admin memberikan update status laporan
- Email berisi: status baru, pesan admin, link ke detail laporan
- Gunakan Gmail SMTP

Bisa gunakan: Flask-Mail

Mohon buatkan:
1. Setup Flask-Mail di app.py
2. Fungsi untuk mengirim email
3. Trigger email ketika status laporan berubah
4. Template email yang nice-looking

Note: Jangan include kredensial real di contoh kode"
```

### **Best Practices untuk Prompting:**

1. **Berikan Konteks Jelas**: Jelaskan framework, tech stack, dan struktur proyek
2. **Jelaskan Requirement Detail**: Apa yang diinginkan, bukan hanya "buat ini"
3. **Paste Kode Relevant**: Jika berhubungan bug/refactor, paste kode yang ada
4. **Sebut Constraints**: "Gunakan Vanilla JS", "Tidak boleh install new library"
5. **Request Format Spesifik**: "Buatkan 3 file terpisah:", "Berikan step-by-step:"
6. **Provide Acceptance Criteria**: Apa yang akan Anda test untuk memvalidasi

---

## 🎨 Customization

### Mengubah Warna Tema
Edit `static/css/style.css` section `:root`:
```css
:root {
    --primary-color: #6B8E71;         /* Ubah warna utama hijau */
    --primary-light: #8CAA86;
    --primary-lighter: #B8D8B8;
    --primary-lightest: #E8F3E8;
    /* ... warna lainnya ... */
}
```

### Mengubah Data Contoh
Edit bagian `SEED DATA` di `app.py` function `init_db()`

### Menambah Role Baru
1. Update database schema di `init_db()`
2. Update login logic
3. Buat new dashboard template
4. Tambahkan route baru
5. Update role check di decorator

---

## 🐛 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solusi:**
```bash
pip install -r requirements.txt
```

### Error: "Address already in use"
**Solusi:** Port 5000 sudah digunakan, ubah di app.py:
```python
app.run(debug=True, host='localhost', port=5001)  # Ganti dengan port lain
```

### Database tidak ter-reset
**Solusi:** Hapus file `database/cura_care.db` lalu jalankan `python app.py` lagi

### File upload tidak berfungsi
**Solusi:** Pastikan folder `static/uploads/` ada dan writable

---

## 📚 Dokumentasi Lengkap

### Routes yang Tersedia

| Route | Method | Role | Deskripsi |
|-------|--------|------|-----------|
| `/` | GET | Public | Landing page |
| `/login` | GET, POST | All | Login page |
| `/logout` | GET | Auth | Logout |
| `/dashboard/siswa` | GET | Siswa | Dashboard siswa |
| `/siswa/form-lapor` | GET, POST | Siswa | Form lapor |
| `/siswa/riwayat-laporan` | GET | Siswa | Riwayat laporan |
| `/siswa/detail-laporan/<id>` | GET | Siswa | Detail laporan |
| `/dashboard/admin` | GET | Admin | Dashboard admin |
| `/admin/kelola-laporan` | GET | Admin | Kelola laporan |
| `/admin/kelola-tips` | GET | Admin | Kelola tips |
| `/admin/tambah-tips` | GET, POST | Admin | Tambah tips |
| `/dashboard/super-admin` | GET | Super Admin | Dashboard super admin |
| `/super-admin/laporan-keseluruhan` | GET | Super Admin | Laporan lengkap |
| `/super-admin/kelola-admin` | GET | Super Admin | Kelola admin |

---

## 🔒 Keamanan

✅ **Fitur Keamanan yang Sudah Implementasi:**
- Password hashing menggunakan Werkzeug
- Session management
- CSRF protection (via Flask sessions)
- Role-based access control
- SQL injection prevention (menggunakan parameterized queries)
- File upload validation

⚠️ **Untuk Production, tambahkan:**
- HTTPS/SSL
- Rate limiting
- Database encryption
- Backup strategy
- Logging dan monitoring

---

## 📞 Support & Maintenance

Jika ada pertanyaan atau ingin customize lebih lanjut, gunakan Copilot dengan template prompting yang sudah disediakan di atas.

---

## 📄 License

Proyek ini dibuat untuk keperluan sekolah dan edukasi.

---

## 🎓 Learning Resources

Jika ingin mempelajari lebih lanjut:
- **Flask**: https://flask.palletsprojects.com/
- **SQLite**: https://www.sqlite.org/docs.html
- **CSS Modern**: https://developer.mozilla.org/en-US/docs/Web/CSS/
- **Vanilla JS**: https://developer.mozilla.org/en-US/docs/Web/JavaScript/

---

**Made with ❤️ for Cura & Care School**

🐢 Cura (Merawat) & Care (Peduli) = Komitmen menjaga fasilitas sekolah untuk jangka panjang
