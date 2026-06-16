# 📊 Database Schema Documentation - Cura & Care School

Dokumentasi lengkap struktur database SQLite untuk aplikasi Cura & Care School.

## 🗄️ Overview Database

**Database File:** `database/cura_care.db`
**Type:** SQLite 3
**Tables:** 3 (users, laporan, tips)
**Relationships:** Foreign Key (laporan.user_id → users.id)

---

## 📋 TABLE: users

Menyimpan informasi pengguna dengan role-based access control.

### Schema

```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    nama TEXT NOT NULL,
    role TEXT NOT NULL,
    email TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Kolom

| Kolom | Type | Constraint | Deskripsi |
|-------|------|-----------|-----------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | ID unik user |
| `username` | TEXT | UNIQUE, NOT NULL | Username untuk login (unik) |
| `password` | TEXT | NOT NULL | Password terenkripsi (hash) |
| `nama` | TEXT | NOT NULL | Nama lengkap pengguna |
| `role` | TEXT | NOT NULL | Role: 'siswa', 'admin', 'super_admin' |
| `email` | TEXT | - | Email pengguna (opsional) |
| `created_at` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Waktu account dibuat |

### Contoh Data

```sql
-- Super Admin
INSERT INTO users VALUES (
    1, 'super_admin', 'hashed_admin123', 'Super Admin Pusat', 
    'super_admin', 'superadmin@curacare.sch.id', '2024-01-01 08:00:00'
)

-- Admin
INSERT INTO users VALUES (
    2, 'admin', 'hashed_admin123', 'Budi Santoso (Petugas Sarpras)',
    'admin', 'admin@curacare.sch.id', '2024-01-01 08:00:00'
)

-- Siswa
INSERT INTO users VALUES (
    3, 'aldi_wijaya', 'hashed_siswa123', 'Aldi Wijaya',
    'siswa', 'aldi@students.curacare.sch.id', '2024-01-01 08:00:00'
)
```

### Role Permissions Matrix

| Role | Login | Buat Laporan | Lihat Riwayat | Proses Laporan | Kelola Tips | Kelola Admin |
|------|-------|-------------|--------------|----------------|-------------|-------------|
| **siswa** | ✅ | ✅ | ✅ (own) | ❌ | ❌ | ❌ |
| **admin** | ✅ | ❌ | ✅ (all) | ✅ | ✅ | ❌ |
| **super_admin** | ✅ | ❌ | ✅ (all) | ✅ | ✅ | ✅ |

### Queries Umum

```sql
-- Cari user berdasarkan username
SELECT * FROM users WHERE username = 'aldi_wijaya'

-- Lihat semua siswa
SELECT * FROM users WHERE role = 'siswa'

-- Lihat semua admin
SELECT * FROM users WHERE role = 'admin'

-- Hitung total siswa
SELECT COUNT(*) as total FROM users WHERE role = 'siswa'
```

---

## 📝 TABLE: laporan

Menyimpan semua pengaduan kerusakan sarana dan prasarana.

### Schema

```sql
CREATE TABLE laporan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    tanggal TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    judul TEXT NOT NULL,
    lokasi TEXT NOT NULL,
    detail TEXT NOT NULL,
    foto TEXT,
    status TEXT DEFAULT 'Pending',
    tanggapan_admin TEXT,
    FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE
)
```

### Kolom

| Kolom | Type | Constraint | Deskripsi |
|-------|------|-----------|-----------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | ID unik laporan |
| `user_id` | INTEGER | NOT NULL, FOREIGN KEY | ID siswa yang membuat laporan |
| `tanggal` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Waktu laporan dibuat |
| `judul` | TEXT | NOT NULL | Judul/ringkasan kerusakan |
| `lokasi` | TEXT | NOT NULL | Lokasi kerusakan (ruangan, area) |
| `detail` | TEXT | NOT NULL | Deskripsi kronologi kerusakan |
| `foto` | TEXT | - | Nama file foto bukti (di static/uploads/) |
| `status` | TEXT | DEFAULT 'Pending' | Status: 'Pending', 'Diproses', 'Selesai' |
| `tanggapan_admin` | TEXT | - | Respons/solusi dari admin |

### Status Flow

```
┌─────────┐
│ Pending │  ← Laporan baru, belum diproses
└────┬────┘
     │ (Admin mulai proses)
     ↓
┌──────────┐
│ Diproses │  ← Sedang ditangani/diperbaiki
└────┬─────┘
     │ (Admin laporan selesai)
     ↓
┌────────┐
│ Selesai│  ← Perbaikan sudah selesai
└────────┘
```

### Contoh Data

```sql
-- Laporan dari siswa (user_id=3)
INSERT INTO laporan VALUES (
    1, 3, '2024-01-10 09:30:00', 'Kaca Jendela Pecah', 
    'Ruang Kelas 10A', 
    'Kaca jendela di bagian timur sudah pecah sebagian besar. Berbahaya bagi siswa.',
    'photo_kaca_pecah.jpg', 'Selesai',
    'Kaca jendela sudah diganti dengan yang baru.'
)

-- Laporan lain (pending)
INSERT INTO laporan VALUES (
    2, 3, '2024-01-12 14:15:00', 'Lampu Koridor Mati',
    'Koridor Lantai 3',
    'Beberapa lampu di koridor lantai 3 sudah mati.',
    NULL, 'Pending', NULL
)
```

### Queries Umum

```sql
-- Lihat semua laporan milik siswa tertentu
SELECT * FROM laporan WHERE user_id = 3 ORDER BY tanggal DESC

-- Lihat laporan berdasarkan status
SELECT * FROM laporan WHERE status = 'Pending' ORDER BY tanggal DESC

-- Lihat laporan dengan nama siswa (JOIN)
SELECT l.*, u.nama as nama_siswa 
FROM laporan l 
JOIN users u ON l.user_id = u.id 
ORDER BY l.tanggal DESC

-- Hitung laporan berdasarkan status
SELECT status, COUNT(*) as total 
FROM laporan 
GROUP BY status

-- Lihat laporan terbaru (untuk landing page)
SELECT l.id, l.judul, l.lokasi, l.tanggal, l.status, u.nama
FROM laporan l 
JOIN users u ON l.user_id = u.id 
ORDER BY l.tanggal DESC 
LIMIT 6
```

### Cascade Delete

Jika user (siswa) dihapus, semua laporan miliknya juga otomatis dihapus.

---

## 💡 TABLE: tips

Menyimpan tips & trik menjaga sarana prasarana yang ditampilkan di landing page.

### Schema

```sql
CREATE TABLE tips (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    judul_tips TEXT NOT NULL,
    isi_tips TEXT NOT NULL,
    ikon_atau_foto TEXT,
    tanggal_dibuat TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
```

### Kolom

| Kolom | Type | Constraint | Deskripsi |
|-------|------|-----------|-----------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | ID unik tips |
| `judul_tips` | TEXT | NOT NULL | Judul tips |
| `isi_tips` | TEXT | NOT NULL | Konten/deskripsi tips |
| `ikon_atau_foto` | TEXT | - | Emoji (🧹) atau path file gambar |
| `tanggal_dibuat` | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Waktu tips dibuat |

### Contoh Data

```sql
-- Tips dengan emoji
INSERT INTO tips VALUES (
    1, 'Bersihkan Meja Rutin',
    'Membersihkan meja belajar secara rutin setiap hari dapat mencegah kerusakan cepat.',
    '🧹', '2024-01-01 08:00:00'
)

-- Tips dengan ikon
INSERT INTO tips VALUES (
    2, 'Matikan Lampu Saat Keluar',
    'Selalu matikan lampu saat meninggalkan ruangan untuk hemat energi.',
    '💡', '2024-01-01 08:00:00'
)

-- Tips dengan foto
INSERT INTO tips VALUES (
    3, 'Cara Membersihkan AC',
    'Filter AC perlu dibersihkan setiap bulan untuk performa optimal.',
    'ac_cleaning.jpg', '2024-01-01 08:00:00'
)
```

### Queries Umum

```sql
-- Lihat semua tips (untuk landing page)
SELECT * FROM tips ORDER BY tanggal_dibuat DESC

-- Cari tips berdasarkan judul
SELECT * FROM tips WHERE judul_tips LIKE '%Lampu%'

-- Lihat tips terbaru
SELECT * FROM tips ORDER BY tanggal_dibuat DESC LIMIT 5

-- Hitung total tips
SELECT COUNT(*) as total FROM tips
```

---

## 🔗 Relationships & Joins

### User ← → Laporan

```
users (1 → ∞) laporan
┌─────────────────┐
│     users       │
├─────────────────┤
│ id (PK)         │ ← ┐
│ username        │    │
│ nama            │    │
│ role            │    │ FOREIGN KEY
│ ...             │    │
└─────────────────┘    │
                       │
┌─────────────────┐    │
│    laporan      │    │
├─────────────────┤    │
│ id (PK)         │    │
│ user_id (FK) ───┤ ──┘
│ judul           │
│ status          │
│ ...             │
└─────────────────┘
```

**Contoh JOIN Query:**
```sql
-- Lihat semua laporan dengan nama siswa
SELECT l.*, u.nama as nama_siswa, u.email
FROM laporan l
INNER JOIN users u ON l.user_id = u.id
ORDER BY l.tanggal DESC
```

---

## 📊 Data Statistics Queries

```sql
-- Total data per table
SELECT COUNT(*) as total_users FROM users;
SELECT COUNT(*) as total_laporan FROM laporan;
SELECT COUNT(*) as total_tips FROM tips;

-- Laporan by status
SELECT status, COUNT(*) as total
FROM laporan
GROUP BY status
ORDER BY total DESC

-- User by role
SELECT role, COUNT(*) as total
FROM users
GROUP BY role

-- Laporan per siswa
SELECT u.nama, COUNT(l.id) as total_laporan
FROM users u
LEFT JOIN laporan l ON u.id = l.user_id
WHERE u.role = 'siswa'
GROUP BY u.id
ORDER BY total_laporan DESC

-- Tips with most recent
SELECT * FROM tips ORDER BY tanggal_dibuat DESC LIMIT 10
```

---

## 🛠️ SQL Maintenance Queries

```sql
-- Backup/Export seluruh data (SQL)
.dump > backup.sql

-- Lihat schema table
.schema laporan

-- Lihat indexes
.indexes laporan

-- Hitung ukuran database
SELECT page_count * page_size as size FROM pragma_page_count(), pragma_page_size()

-- Vacuum database (optimasi)
VACUUM

-- Lihat foreign key
PRAGMA foreign_key_list(laporan)
```

---

## 🔐 Security Considerations

### Password Storage
- ✅ Menggunakan Werkzeug `generate_password_hash()`
- ✅ Never store plain text password
- ✅ Use strong hash algorithm (werkzeug default: PBKDF2)

### SQL Injection Prevention
- ✅ Menggunakan parameterized queries (?)
- ✅ Tidak ada string concatenation dengan user input

Contoh aman:
```python
# AMAN - gunakan placeholder
c.execute('SELECT * FROM users WHERE username = ?', (username,))

# TIDAK AMAN - jangan concatenate
# c.execute(f"SELECT * FROM users WHERE username = '{username}'")
```

### Data Integrity
- ✅ Foreign Key constraints enabled
- ✅ Cascade delete untuk referential integrity
- ✅ NOT NULL constraints pada field penting

---

## 📈 Database Growth Estimation

| Scenario | Users | Laporan | Tips | Approx Size |
|----------|-------|---------|------|-----------|
| **Small** (1 bulan) | 100 | 500 | 20 | ~2 MB |
| **Medium** (1 tahun) | 500 | 5,000 | 50 | ~10 MB |
| **Large** (3 tahun) | 1,000 | 15,000 | 100 | ~30 MB |

---

## 🔄 Database Export/Import

### Export Data ke CSV

```python
import sqlite3
import csv

conn = sqlite3.connect('database/cura_care.db')
c = conn.cursor()

# Export laporan
c.execute('SELECT * FROM laporan')
with open('laporan_export.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow([desc[0] for desc in c.description])
    writer.writerows(c.fetchall())
```

### Backup Database

```bash
# Copy database file
copy database\cura_care.db database\cura_care_backup.db

# Atau menggunakan Python
import shutil
shutil.copy('database/cura_care.db', 'database/cura_care_backup.db')
```

---

## ❓ FAQ

**Q: Bagaimana cara reset database?**
A: Hapus file `database/cura_care.db` dan jalankan `python app.py` lagi.

**Q: Bisakah saya menambah kolom baru ke table?**
A: Ya, edit `init_db()` di `app.py` tapi perlu reset database. Atau gunakan `ALTER TABLE`.

**Q: Apakah SQLite cocok untuk production?**
A: Cocok untuk skala kecil-menengah. Untuk skala besar, gunakan PostgreSQL atau MySQL.

**Q: Bagaimana cara backup data?**
A: Simpan copy file `database/cura_care.db` secara teratur.

---

**Database Documentation Complete** 🎉

Untuk SQL query lanjutan, refer ke: https://www.sqlite.org/docs.html
