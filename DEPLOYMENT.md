# 🚀 DEPLOYMENT GUIDE - Cura & Care School

Panduan meluncurkan aplikasi Cura & Care School ke production.

---

## 🖥️ Option 1: Deploy di PythonAnywhere (Recommended untuk Pemula)

### Langkah 1: Sign Up
1. Kunjungi: https://www.pythonanywhere.com
2. Buat akun gratis
3. Konfirmasi email

### Langkah 2: Upload Aplikasi
1. Di PythonAnywhere, buka "Files"
2. Buat folder baru: `cura_care_school`
3. Upload semua file dari komputer Anda:
   ```
   - app.py
   - requirements.txt
   - templates/ (folder)
   - static/ (folder)
   ```

### Langkah 3: Setup Virtual Environment
Di Console PythonAnywhere:
```bash
cd /home/YOUR_USERNAME/cura_care_school

# Buat virtual environment
mkvirtualenv --python=/usr/bin/python3.10 curacare

# Install dependencies
pip install -r requirements.txt
```

### Langkah 4: Configure Web App
1. Pergi ke tab "Web"
2. Klik "Add a new web app"
3. Pilih Python framework: Flask
4. Pilih Python version: 3.10
5. Path ke WSGI file: `/home/YOUR_USERNAME/cura_care_school/app.py:app`

### Langkah 5: Edit WSGI File
Di PythonAnywhere Web tab, edit WSGI file:
```python
import sys
import os

# Add project to path
project_home = '/home/YOUR_USERNAME/cura_care_school'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Add virtual environment to path
activate_this = '/home/YOUR_USERNAME/.virtualenvs/curacare/bin/activate_this.py'
with open(activate_this) as f:
    exec(f.read(), {'__file__': activate_this})

from app import app as application
```

### Langkah 6: Reload Web App
1. Di Web tab, klik "Reload"
2. Aplikasi siap di: `https://YOUR_USERNAME.pythonanywhere.com`

---

## 🐳 Option 2: Deploy di Heroku

### Langkah 1: Siapkan Heroku CLI
```bash
# Download Heroku CLI dari: https://devcenter.heroku.com/articles/heroku-cli

# Login ke Heroku
heroku login
```

### Langkah 2: Buat Procfile
Buat file `Procfile` (tanpa extension) di root directory:
```
web: gunicorn app:app
```

### Langkah 3: Update requirements.txt
Tambahkan gunicorn:
```bash
pip install gunicorn
pip freeze > requirements.txt
```

File requirements.txt harus berisi:
```
Flask==2.3.2
Werkzeug==2.3.6
gunicorn==20.1.0
```

### Langkah 4: Initialize Git Repository
```bash
cd c:\sarpras\cura_care_school
git init
git add .
git commit -m "Initial commit: Cura & Care School"
```

### Langkah 5: Create Heroku App
```bash
heroku create your-app-name-cura-care
```

### Langkah 6: Deploy
```bash
git push heroku main
```

Atau jika menggunakan branch master:
```bash
git push heroku master
```

### Langkah 7: Open App
```bash
heroku open
```

Aplikasi siap di: `https://your-app-name-cura-care.herokuapp.com`

---

## ☁️ Option 3: Deploy di DigitalOcean App Platform

### Langkah 1: Sign Up
- Kunjungi: https://www.digitalocean.com
- Buat akun dan link credit card

### Langkah 2: Create App
1. Di dashboard, pilih "Apps"
2. Klik "Create Apps"
3. Connect GitHub repository Anda

### Langkah 3: Configure
- **Name**: cura-care-school
- **Resource Type**: Python
- **HTTP Routes**: Auto-detect

### Langkah 4: Environment Variables
Add environment variables:
```
FLASK_ENV=production
```

### Langkah 5: Deploy
Klik "Deploy" dan tunggu selesai.

---

## 🔒 Production Configuration

### Update app.py untuk Production

Ubah bagian akhir app.py:

```python
if __name__ == '__main__':
    init_db()
    
    # Production configuration
    import os
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    
    app.run(
        debug=debug_mode,
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 5000))
    )
```

### Environment Variables

Buat file `.env` (jangan commit ke git):
```
FLASK_ENV=production
DATABASE_PATH=/path/to/database
SECRET_KEY=your-super-secret-key-here
```

### Update .gitignore

Pastikan `.env` ada di `.gitignore`:
```
.env
.env.local
*.db
```

---

## 📊 Database Management Production

### Backup Strategy
```bash
# Backup database harian
0 2 * * * cp /path/to/database/cura_care.db /backups/cura_care_$(date +\%Y\%m\%d).db
```

### Database Upgrade Path
Jika perlu upgrade database:
1. Create backup
2. Test di development dulu
3. Run migration script
4. Verify data integrity
5. Monitor production

---

## 🔧 Troubleshooting Deployment

### Error: Module not found
```bash
pip install -r requirements.txt
```

### Error: Database not found
Pastikan folder database dibuat:
```python
import os
os.makedirs('database', exist_ok=True)
```

### Error: Static files not found
Pastikan path static benar:
```python
app.config['STATIC_FOLDER'] = 'static'
```

### Error: Upload folder permission
```bash
chmod 755 static/uploads
```

---

## 📈 Performance Optimization

### Enable Caching
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/')
@cache.cached(timeout=300)
def landing_page():
    # ...
```

### Database Connection Pooling
```python
# Untuk production, gunakan connection pooling
# Tambah di app.py:
app.config['DATABASE_POOL_SIZE'] = 10
```

### Static File CDN
Gunakan CDN untuk static files:
```html
<!-- Di production, ubah path static ke CDN -->
<link rel="stylesheet" href="https://cdn.example.com/css/style.css">
```

---

## 🛡️ Security Checklist

Sebelum production:

- [ ] Ubah `SECRET_KEY` ke nilai random yang kuat
- [ ] Aktifkan HTTPS (TLS/SSL)
- [ ] Setup rate limiting
- [ ] Enable CORS jika ada API
- [ ] Setup logging dan monitoring
- [ ] Regular backup database
- [ ] Update dependencies ke latest stable
- [ ] Remove debug mode
- [ ] Setup error tracking (Sentry)
- [ ] Configure firewall rules

---

## 📝 SSL/HTTPS Setup

### Di PythonAnywhere
1. Buka Web tab
2. Pilih "SSL Certificate"
3. Upload certificate atau gunakan Let's Encrypt gratis

### Di Heroku
```bash
# Automatic HTTPS
heroku certs:auto:enable
```

### Di DigitalOcean
- Automatic setup dengan Let's Encrypt

---

## 👀 Monitoring & Logs

### PythonAnywhere
- Error log: Web tab → Error log
- Access log: Web tab → Access log

### Heroku
```bash
heroku logs --tail
heroku logs -f
```

### DigitalOcean
- Logs tersedia di dashboard

---

## 🔄 Continuous Deployment

### Setup Auto-Deploy dari GitHub

#### Untuk Heroku:
```bash
heroku config:set GITHUB_TOKEN=your_github_token
```

Kemudian enable auto-deploy di Heroku dashboard.

#### Untuk DigitalOcean:
1. Connect GitHub
2. Enable auto-deploy
3. Setiap push ke main branch akan auto-deploy

---

## 💰 Cost Estimate

| Platform | Tier | Price/Month | Notes |
|----------|------|-----------|-------|
| **PythonAnywhere** | Beginner | $5 | Good for learning |
| **Heroku** | Free/Hobby | $0-7 | Easy to start |
| **DigitalOcean** | Starter | $4-5 | More control |
| **AWS** | Free/Paid | $0+ | Most expensive |

---

## 🚨 Before Going Live

Checklist final:
1. [ ] Test semua features di production environment
2. [ ] Load test dengan banyak user
3. [ ] Security audit
4. [ ] Backup testing
5. [ ] Document deployment process
6. [ ] Setup monitoring
7. [ ] Create runbook untuk incident response
8. [ ] Notify users tentang go-live
9. [ ] Monitor logs first 24 hours
10. [ ] Celebrate! 🎉

---

## 📞 Support Resources

- **PythonAnywhere Docs**: https://help.pythonanywhere.com
- **Heroku Docs**: https://devcenter.heroku.com
- **DigitalOcean Docs**: https://docs.digitalocean.com
- **Flask Docs**: https://flask.palletsprojects.com

---

**Good luck deploying! 🚀**

Untuk bantuan lebih lanjut, gunakan Copilot dengan platform deployment yang Anda pilih.
