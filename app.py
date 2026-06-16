"""
CURA & CARE SCHOOL - Web Aplikasi Pengaduan Sarana dan Prasarana
Backend Flask dengan SQLite
Author: School IT Department
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify, send_from_directory
from datetime import datetime, timedelta
from functools import wraps
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

# ============================================
# KONFIGURASI APLIKASI
# ============================================
app = Flask(__name__)
app.secret_key = 'cura_care_school_secret_key_2024'
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'static', 'uploads')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16 MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Buat folder uploads jika belum ada
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# ============================================
# CUSTOM JINJA2 FILTERS
# ============================================
@app.template_filter('strftime')
def jinja_strftime(date_obj, format_string='%d %b %Y'):
    """Custom strftime filter untuk Jinja2"""
    if isinstance(date_obj, str):
        try:
            date_obj = datetime.strptime(date_obj, '%Y-%m-%d %H:%M:%S')
        except:
            try:
                date_obj = datetime.strptime(date_obj, '%Y-%m-%d')
            except:
                return date_obj
    if isinstance(date_obj, datetime):
        return date_obj.strftime(format_string)
    return date_obj

# ============================================
# INISIALISASI DATABASE
# ============================================
DATABASE = os.path.join(os.path.dirname(__file__), 'database', 'cura_care.db')
os.makedirs(os.path.dirname(DATABASE), exist_ok=True)

def init_db():
    """Inisialisasi database dengan tabel dan data contoh"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Hapus tabel lama jika ada (untuk reset)
    c.execute('DROP TABLE IF EXISTS tips')
    c.execute('DROP TABLE IF EXISTS laporan')
    c.execute('DROP TABLE IF EXISTS users')
    
    # Tabel USERS
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            nama TEXT NOT NULL,
            role TEXT NOT NULL,
            email TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tabel LAPORAN
    c.execute('''
        CREATE TABLE IF NOT EXISTS laporan (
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
    ''')
    
    # Tabel TIPS
    c.execute('''
        CREATE TABLE IF NOT EXISTS tips (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul_tips TEXT NOT NULL,
            isi_tips TEXT NOT NULL,
            ikon_atau_foto TEXT,
            tanggal_dibuat TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # ============================================
    # SEED DATA (Data Contoh Awal)
    # ============================================
    
    # Insert Super Admin
    super_admin_password = generate_password_hash('admin123')
    c.execute('''INSERT INTO users (username, password, nama, role, email) 
                 VALUES (?, ?, ?, ?, ?)''',
              ('super_admin', super_admin_password, 'Super Admin Pusat', 'super_admin', 'superadmin@curacare.sch.id'))
    
    # Insert Admin (Petugas Sarpras)
    admin_password = generate_password_hash('admin123')
    c.execute('''INSERT INTO users (username, password, nama, role, email) 
                 VALUES (?, ?, ?, ?, ?)''',
              ('admin', admin_password, 'Budi Santoso (Petugas Sarpras)', 'admin', 'admin@curacare.sch.id'))
    
    # Insert Siswa
    siswa_password = generate_password_hash('siswa123')
    c.execute('''INSERT INTO users (username, password, nama, role, email) 
                 VALUES (?, ?, ?, ?, ?)''',
              ('aldi_wijaya', siswa_password, 'Aldi Wijaya', 'siswa', 'aldi@students.curacare.sch.id'))
    
    c.execute('''INSERT INTO users (username, password, nama, role, email) 
                 VALUES (?, ?, ?, ?, ?)''',
              ('siti_nurhaliza', siswa_password, 'Siti Nurhaliza', 'siswa', 'siti@students.curacare.sch.id'))
    
    # Insert Laporan Contoh (yang dibuat oleh siswa Aldi)
    aldi_id = 3
    
    laporan_data = [
        (aldi_id, datetime.now() - timedelta(days=5), 'Kaca Jendela Kelas 10A Pecah', 
         'Ruang Kelas 10A', 'Kaca jendela di bagian timur sudah pecah sebagian besar. Berbahaya bagi siswa dan mempengaruhi pencahayaan ruangan.', 
         None, 'Selesai', 'Kaca jendela sudah diganti dengan yang baru. Pemeliharaan selesai pada 2024-12-01.'),
        
        (aldi_id, datetime.now() - timedelta(days=3), 'Pintu Toilet Rusak (Grendel Macet)', 
         'Kamar Mandi Siswa Lantai 2', 'Grendel pintu toilet tidak bisa ditarik kembali, menyulitkan siswa masuk. Sudah terjadi selama 2 hari.', 
         None, 'Diproses', 'Teknisi sudah dipanggil, sedang menunggu spare part grendel.'),
        
        (aldi_id, datetime.now() - timedelta(days=1), 'Lampu Koridor Mati', 
         'Koridor Lantai 3', 'Beberapa lampu di koridor lantai 3 sudah mati, membuat area gelap dan tidak aman untuk perjalanan siswa.', 
         None, 'Pending', None),
        
        (2, datetime.now() - timedelta(days=4), 'Meja Praktik Laboratorium Rusak', 
         'Laboratorium IPA', 'Meja praktik nomor 5 dan 6 sudah tidak rata dan kurang stabil. Khawatir jatuh saat digunakan.', 
         None, 'Diproses', 'Meja sedang dalam perbaikan di bengkel.'),
    ]
    
    for laporan in laporan_data:
        c.execute('''INSERT INTO laporan (user_id, tanggal, judul, lokasi, detail, foto, status, tanggapan_admin) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', laporan)
    
    # Insert Tips & Trik Contoh
    tips_data = [
        ('Bersihkan Meja Rutin', 
         'Membersihkan meja belajar secara rutin setiap hari dapat mencegah kerusakan cepat. Gunakan kain lembut dan pembersih non-abrasif.',
         '🧹'),
        
        ('Jangan Menutup Pintu dengan Kasar', 
         'Selalu tutup pintu dengan perlahan dan hati-hati. Menutup pintu dengan kasar dapat merusak engsel dan grendel pintu dalam jangka panjang.',
         '🚪'),
        
        ('Periksa AC Secara Berkala', 
         'AC perlu diperiksa setiap bulan untuk memastikan filter bersih. AC yang terjaga dengan baik akan lebih awet dan hemat energi.',
         '❄️'),
        
        ('Hindari Menempel Poster dengan Paku', 
         'Jangan gunakan paku untuk menempel poster di dinding sekolah. Gunakan lakban khusus atau poster tack yang aman dan tidak merusak cat.',
         '📌'),
        
        ('Laporkan Kerusakan Segera', 
         'Jika Anda menemukan kerusakan pada sarana sekolah, segera laporkan melalui aplikasi ini. Penanganan cepat dapat mencegah kerusakan lebih lanjut.',
         '🔔'),
        
        ('Matikan Lampu Saat Keluar Kelas', 
         'Selalu matikan lampu, kipas angin, dan peralatan elektronik lainnya saat kelas selesai. Hemat energi dan panjangkan umur peralatan.',
         '💡'),
    ]
    
    for tips in tips_data:
        c.execute('''INSERT INTO tips (judul_tips, isi_tips, ikon_atau_foto) 
                     VALUES (?, ?, ?)''', tips)
    
    conn.commit()
    conn.close()
    print("✅ Database berhasil diinisialisasi dengan data contoh!")

# ============================================
# FUNGSI HELPER DATABASE
# ============================================
def get_db_connection():
    """Buat koneksi database"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def allowed_file(filename):
    """Cek apakah file extension diperbolehkan"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ============================================
# DECORATOR UNTUK AUTENTIKASI
# ============================================
def login_required(f):
    """Decorator untuk melindungi route yang memerlukan login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def role_required(required_roles):
    """Decorator untuk melindungi route berdasarkan role"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                return redirect(url_for('login'))
            
            conn = get_db_connection()
            c = conn.cursor()
            c.execute('SELECT role FROM users WHERE id = ?', (session['user_id'],))
            user = c.fetchone()
            conn.close()
            
            if user['role'] not in required_roles:
                return redirect(url_for('login'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

# ============================================
# ROUTES - PUBLIK
# ============================================

@app.route('/')
def landing_page():
    """Halaman landing publik dengan daftar laporan terkini dan tips"""
    conn = get_db_connection()
    c = conn.cursor()
    
    # Ambil laporan terbaru (order by id DESC)
    c.execute('''
        SELECT l.id, l.judul, l.lokasi, l.tanggal, l.status, l.detail, l.foto, u.nama 
        FROM laporan l 
        JOIN users u ON l.user_id = u.id 
        ORDER BY l.tanggal DESC 
        LIMIT 6
    ''')
    laporan = c.fetchall()
    
    # Ambil semua tips
    c.execute('SELECT * FROM tips ORDER BY tanggal_dibuat DESC')
    tips = c.fetchall()
    
    conn.close()
    
    return render_template('landing.html', laporan=laporan, tips=tips)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Halaman login untuk semua role"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        
        if not username or not password:
            return render_template('login.html', error='Username dan password harus diisi!')
        
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('SELECT id, password, role, nama FROM users WHERE username = ?', (username,))
        user = c.fetchone()
        conn.close()
        
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = username
            session['role'] = user['role']
            session['nama'] = user['nama']
            
            # Auto-redirect berdasarkan role
            if user['role'] == 'siswa':
                return redirect(url_for('dashboard_siswa'))
            elif user['role'] == 'admin':
                return redirect(url_for('dashboard_admin'))
            elif user['role'] == 'super_admin':
                return redirect(url_for('dashboard_super_admin'))
        else:
            return render_template('login.html', error='Username atau password salah!')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('landing_page'))

# ============================================
# ROUTES - DASHBOARD SISWA
# ============================================

@app.route('/dashboard/siswa')
@login_required
@role_required(['siswa'])
def dashboard_siswa():
    """Dashboard siswa - menu utama"""
    conn = get_db_connection()
    c = conn.cursor()
    
    # Hitung statistik laporan siswa
    c.execute('''
        SELECT status, COUNT(*) as count 
        FROM laporan 
        WHERE user_id = ? 
        GROUP BY status
    ''', (session['user_id'],))
    stats = {row['status']: row['count'] for row in c.fetchall()}
    
    conn.close()
    
    return render_template('dashboard_siswa.html', 
                          stats=stats, 
                          nama=session.get('nama'))

@app.route('/siswa/form-lapor', methods=['GET', 'POST'])
@login_required
@role_required(['siswa'])
def form_lapor():
    """Form pengaduan laporan baru"""
    if request.method == 'POST':
        judul = request.form.get('judul', '').strip()
        lokasi = request.form.get('lokasi', '').strip()
        detail = request.form.get('detail', '').strip()
        
        # Validasi input
        if not all([judul, lokasi, detail]):
            return render_template('form_lapor.html', error='Semua field harus diisi!')
        
        # Handle file upload
        foto = None
        if 'foto' in request.files:
            file = request.files['foto']
            if file and file.filename and allowed_file(file.filename):
                # Generate filename dengan timestamp
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = secure_filename(timestamp + file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                foto = filename
        
        # Simpan ke database
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('''
            INSERT INTO laporan (user_id, judul, lokasi, detail, foto, status) 
            VALUES (?, ?, ?, ?, ?, 'Pending')
        ''', (session['user_id'], judul, lokasi, detail, foto))
        conn.commit()
        conn.close()
        
        return redirect(url_for('riwayat_laporan'))
    
    return render_template('form_lapor.html')

@app.route('/siswa/riwayat-laporan')
@login_required
@role_required(['siswa'])
def riwayat_laporan():
    """Halaman riwayat laporan siswa"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        SELECT * FROM laporan 
        WHERE user_id = ? 
        ORDER BY tanggal DESC
    ''', (session['user_id'],))
    laporan = c.fetchall()
    conn.close()
    
    return render_template('riwayat_laporan.html', laporan=laporan)

@app.route('/siswa/detail-laporan/<int:laporan_id>')
@login_required
@role_required(['siswa'])
def detail_laporan_siswa(laporan_id):
    """Detail laporan siswa"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM laporan WHERE id = ? AND user_id = ?', 
              (laporan_id, session['user_id']))
    laporan = c.fetchone()
    conn.close()
    
    if not laporan:
        return redirect(url_for('riwayat_laporan'))
    
    return render_template('detail_laporan_siswa.html', laporan=laporan)

# ============================================
# ROUTES - DASHBOARD ADMIN
# ============================================

@app.route('/dashboard/admin')
@login_required
@role_required(['admin', 'super_admin'])
def dashboard_admin():
    """Dashboard admin - menu utama"""
    conn = get_db_connection()
    c = conn.cursor()
    
    # Hitung statistik laporan
    c.execute('''
        SELECT status, COUNT(*) as count 
        FROM laporan 
        GROUP BY status
    ''')
    stats = {row['status']: row['count'] for row in c.fetchall()}
    
    # Total laporan
    c.execute('SELECT COUNT(*) as total FROM laporan')
    total_laporan = c.fetchone()['total']
    
    conn.close()
    
    return render_template('dashboard_admin.html', 
                          stats=stats, 
                          total_laporan=total_laporan,
                          nama=session.get('nama'))

@app.route('/admin/kelola-laporan')
@login_required
@role_required(['admin', 'super_admin'])
def kelola_laporan():
    """Halaman kelola semua laporan"""
    # Filter berdasarkan status jika ada
    status_filter = request.args.get('status', 'all')
    
    conn = get_db_connection()
    c = conn.cursor()
    
    if status_filter != 'all':
        c.execute('''
            SELECT l.*, u.nama as nama_siswa 
            FROM laporan l 
            JOIN users u ON l.user_id = u.id 
            WHERE l.status = ? 
            ORDER BY l.tanggal DESC
        ''', (status_filter,))
    else:
        c.execute('''
            SELECT l.*, u.nama as nama_siswa 
            FROM laporan l 
            JOIN users u ON l.user_id = u.id 
            ORDER BY l.tanggal DESC
        ''')
    
    laporan = c.fetchall()
    conn.close()
    
    return render_template('kelola_laporan.html', laporan=laporan, status_filter=status_filter)

@app.route('/admin/detail-laporan/<int:laporan_id>')
@login_required
@role_required(['admin', 'super_admin'])
def detail_laporan_admin(laporan_id):
    """Detail laporan untuk admin dengan opsi edit status"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        SELECT l.*, u.nama as nama_siswa 
        FROM laporan l 
        JOIN users u ON l.user_id = u.id 
        WHERE l.id = ?
    ''', (laporan_id,))
    laporan = c.fetchone()
    conn.close()
    
    if not laporan:
        return redirect(url_for('kelola_laporan'))
    
    return render_template('detail_laporan_admin.html', laporan=laporan)

@app.route('/admin/proses-laporan/<int:laporan_id>', methods=['POST'])
@login_required
@role_required(['admin', 'super_admin'])
def proses_laporan(laporan_id):
    """Proses laporan - ubah status dan tambah tanggapan admin"""
    status = request.form.get('status', '').strip()
    tanggapan = request.form.get('tanggapan', '').strip()
    
    if status not in ['Pending', 'Diproses', 'Selesai']:
        return jsonify({'error': 'Status tidak valid'}), 400
    
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        UPDATE laporan 
        SET status = ?, tanggapan_admin = ? 
        WHERE id = ?
    ''', (status, tanggapan, laporan_id))
    conn.commit()
    conn.close()
    
    return redirect(url_for('detail_laporan_admin', laporan_id=laporan_id))

@app.route('/admin/kelola-tips')
@login_required
@role_required(['admin', 'super_admin'])
def kelola_tips():
    """Halaman kelola tips & trik"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('SELECT * FROM tips ORDER BY tanggal_dibuat DESC')
    tips = c.fetchall()
    conn.close()
    
    return render_template('kelola_tips.html', tips=tips)

@app.route('/admin/tambah-tips', methods=['GET', 'POST'])
@login_required
@role_required(['admin', 'super_admin'])
def tambah_tips():
    """Form tambah tips baru"""
    if request.method == 'POST':
        judul = request.form.get('judul', '').strip()
        isi = request.form.get('isi', '').strip()
        
        if not all([judul, isi]):
            return render_template('tambah_tips.html', error='Judul dan isi tips harus diisi!')
        
        # Handle file upload untuk ikon/foto
        ikon = None
        if 'ikon' in request.files:
            file = request.files['ikon']
            if file and file.filename and allowed_file(file.filename):
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = secure_filename(timestamp + file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                ikon = filename
        
        # Jika tidak ada file, ambil dari form emoji atau text
        if not ikon:
            ikon = request.form.get('emoji', '').strip() or '📝'
        
        # Simpan ke database
        conn = get_db_connection()
        c = conn.cursor()
        c.execute('''
            INSERT INTO tips (judul_tips, isi_tips, ikon_atau_foto) 
            VALUES (?, ?, ?)
        ''', (judul, isi, ikon))
        conn.commit()
        conn.close()
        
        return redirect(url_for('kelola_tips'))
    
    return render_template('tambah_tips.html')

@app.route('/admin/hapus-tips/<int:tips_id>', methods=['POST'])
@login_required
@role_required(['admin', 'super_admin'])
def hapus_tips(tips_id):
    """Hapus tips dari database"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('DELETE FROM tips WHERE id = ?', (tips_id,))
    conn.commit()
    conn.close()
    
    return redirect(url_for('kelola_tips'))

# ============================================
# ROUTES - DASHBOARD SUPER ADMIN
# ============================================

@app.route('/dashboard/super-admin')
@login_required
@role_required(['super_admin'])
def dashboard_super_admin():
    """Dashboard super admin - kelola admin dan statistik keseluruhan"""
    conn = get_db_connection()
    c = conn.cursor()
    
    # Statistik keseluruhan
    c.execute('SELECT COUNT(*) as total FROM users WHERE role = "siswa"')
    total_siswa = c.fetchone()['total']
    
    c.execute('SELECT COUNT(*) as total FROM laporan')
    total_laporan = c.fetchone()['total']
    
    c.execute('SELECT COUNT(*) as total FROM tips')
    total_tips = c.fetchone()['total']
    
    # Laporan by status
    c.execute('''
        SELECT status, COUNT(*) as count 
        FROM laporan 
        GROUP BY status
    ''')
    stats = {row['status']: row['count'] for row in c.fetchall()}
    
    # Daftar admin
    c.execute('SELECT id, username, nama, email FROM users WHERE role = "admin"')
    admins = c.fetchall()
    
    conn.close()
    
    return render_template('dashboard_super_admin.html',
                          total_siswa=total_siswa,
                          total_laporan=total_laporan,
                          total_tips=total_tips,
                          stats=stats,
                          admins=admins,
                          nama=session.get('nama'))

@app.route('/super-admin/laporan-keseluruhan')
@login_required
@role_required(['super_admin'])
def laporan_keseluruhan():
    """Halaman laporan keseluruhan untuk super admin"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        SELECT l.*, u.nama as nama_siswa 
        FROM laporan l 
        JOIN users u ON l.user_id = u.id 
        ORDER BY l.tanggal DESC
    ''')
    laporan = c.fetchall()
    conn.close()
    
    return render_template('laporan_keseluruhan.html', laporan=laporan)

@app.route('/super-admin/kelola-admin')
@login_required
@role_required(['super_admin'])
def kelola_admin():
    """Halaman kelola admin pengguna"""
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        SELECT id, username, nama, email, created_at 
        FROM users 
        WHERE role = "admin"
        ORDER BY created_at DESC
    ''')
    admins = c.fetchall()
    conn.close()
    
    return render_template('kelola_admin.html', admins=admins)

@app.route('/super-admin/tambah-admin', methods=['GET', 'POST'])
@login_required
@role_required(['super_admin'])
def tambah_admin():
    """Form tambah admin baru"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        nama = request.form.get('nama', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()
        confirm_password = request.form.get('confirm_password', '').strip()
        
        # Validasi
        if not all([username, nama, email, password, confirm_password]):
            return render_template('tambah_admin.html', error='Semua field harus diisi!')
        
        if password != confirm_password:
            return render_template('tambah_admin.html', error='Password tidak cocok!')
        
        if len(password) < 6:
            return render_template('tambah_admin.html', error='Password minimal 6 karakter!')
        
        try:
            conn = get_db_connection()
            c = conn.cursor()
            c.execute('''
                INSERT INTO users (username, password, nama, role, email) 
                VALUES (?, ?, ?, ?, ?)
            ''', (username, generate_password_hash(password), nama, 'admin', email))
            conn.commit()
            conn.close()
            
            return redirect(url_for('kelola_admin'))
        except sqlite3.IntegrityError:
            return render_template('tambah_admin.html', error='Username sudah terdaftar!')
    
    return render_template('tambah_admin.html')

@app.route('/super-admin/hapus-admin/<int:admin_id>', methods=['POST'])
@login_required
@role_required(['super_admin'])
def hapus_admin(admin_id):
    """Hapus admin"""
    # Jangan hapus diri sendiri
    if admin_id == session['user_id']:
        return redirect(url_for('kelola_admin'))
    
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('DELETE FROM users WHERE id = ? AND role = "admin"', (admin_id,))
    conn.commit()
    conn.close()
    
    return redirect(url_for('kelola_admin'))

# ============================================
# ROUTES - STATIC FILES
# ============================================

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    """Serve uploaded files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

# ============================================
# ERROR HANDLERS
# ============================================

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def server_error(error):
    """Handle 500 errors"""
    return render_template('500.html'), 500

# ============================================
# JALANKAN APLIKASI
# ============================================

if __name__ == '__main__':
    # Inisialisasi database saat aplikasi dimulai
    init_db()
    
    # Jalankan Flask development server
    print("=" * 60)
    print("🐢 CURA & CARE SCHOOL - Aplikasi Web Pengaduan Sarpras")
    print("=" * 60)
    print("📍 Akses aplikasi di: http://localhost:5000")
    print("\n📝 Akun Contoh yang Tersedia:")
    print("  - Super Admin: super_admin / admin123")
    print("  - Admin:       admin / admin123")
    print("  - Siswa:       aldi_wijaya / siswa123")
    print("                 siti_nurhaliza / siswa123")
    print("=" * 60)
    
    app.run(debug=True, host='localhost', port=5000)
