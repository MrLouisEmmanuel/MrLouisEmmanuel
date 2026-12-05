# Panduan Publikasi & Pemeliharaan GitHub Profile (`@MrLouisEmmanuel`)

Repositori ini dirancang khusus untuk menjadi **Special Profile Repository** GitHub (`MrLouisEmmanuel/MrLouisEmmanuel`) dengan gaya visual **Editorial Optical Studio** yang selaras dengan website portfolio Anda.

---

## 1. Publikasi ke GitHub (Pertama Kali)

1. Buat repositori baru di GitHub dengan nama **persis sama dengan username Anda**: `MrLouisEmmanuel` (pilih **Public**, tanpa centang *Add a README file*).
2. Jalankan perintah berikut di folder `d:\Project\Github-Profile`:

```powershell
git init -b main
git add .
git commit -m "feat: launch Editorial Optical Studio GitHub profile"
git remote add origin https://github.com/MrLouisEmmanuel/MrLouisEmmanuel.git
git push -u origin main
```

---

## 2. Mengaktifkan Auto-Update Kartu Statistik SVG (Public + Private)

Workflow `.github/workflows/update-github-stats.yml` sudah dikonfigurasi berjalan otomatis setiap hari pukul **07:30 WIB (`00:30 UTC`)** serta bisa dipicu manual kapan saja.

### A. Izin Dasar Workflow
1. Buka repo `MrLouisEmmanuel/MrLouisEmmanuel` di GitHub.
2. Masuk ke **Settings → Actions → General → Workflow permissions**, pilih **Read and write permissions**, lalu klik **Save**.

### B. Menampilkan Aktivitas **Public + Private** (Direkomendasikan)
Agar kartu **GitHub Activity & Telemetry** menghitung kontribusi, jumlah repo (`public · private`), distribusi bahasa, dan matriks 52 minggu dari **kedua repo Public maupun Private** (tanpa membocorkan nama/kode repo private):

1. **Aktifkan Private Contributions di Profil GitHub:**
   - Buka **GitHub Settings → Public profile** (`https://github.com/settings/profile`).
   - Gulir ke bagian **Contributions & Activity**, centang **Include private contributions on my profile**, lalu klik **Update preferences**.
2. **Buat Personal Access Token (Classic):**
   - Buka **GitHub Settings → Developer settings → Personal access tokens → Tokens (classic)** (`https://github.com/settings/tokens`).
   - Klik **Generate new token → Generate new token (classic)**.
   - Isi **Note**: `GitHub Profile Telemetry` dan pilih masa berlaku (misal `No expiration` atau `1 year`).
   - Centang **2 scope** berikut:
     - `repo` *(diperlukan untuk membaca statistik & bahasa repo private)*
     - `read:user` *(diperlukan untuk membaca profil & kalender kontribusi)*
   - Klik **Generate token** lalu salin token `ghp_...` yang muncul.
3. **Simpan Token sebagai Repository Secret:**
   - Buka repo `MrLouisEmmanuel/MrLouisEmmanuel` → **Settings → Secrets and variables → Actions**.
   - Klik **New repository secret**.
   - Isi **Name** persis: `PROFILE_TOKEN`
   - Tempel token `ghp_...` di kolom **Secret**, lalu klik **Add secret**.
4. **Jalankan Sinkronisasi Pertama Kali:**
   - Buka tab **Actions → Update GitHub Profile Stats SVG → Run workflow → Run workflow**.
   - Tunggu ~15 detik hingga selesai hijau — `assets/stats-dark.svg` & `assets/stats-light.svg` otomatis ter-commit dengan data penuh **Public + Private**!

> **Keamanan & Privasi:** Script `scripts/generate_stats.py` hanya mengambil **angka agregat** (jumlah kontribusi, jumlah repo, persentase bahasa, dan intensitas harian) — **tidak pernah** menampilkan nama, deskripsi, atau isi repo private Anda di dalam SVG.

---

## 3. Mengganti Placeholder URL Website Portfolio (Setelah Deploy)

Semua tautan menuju website portfolio di `README.md` menggunakan satu placeholder seragam:

```text
https://YOUR-PORTFOLIO-DOMAIN.com
```

Ketika website portfolio Anda sudah live di hosting (misal `https://louisemmanuel.dev`), cukup jalankan **1 perintah**:

```powershell
python scripts/update_portfolio_url.py https://domain-portfolio-anda.com
git add README.md
git commit -m "chore: connect live portfolio domain"
git push
```

---

## 4. Sinkronisasi Sidebar Profil & 6 Pinned Repositories

Agar halaman GitHub Anda (dan halaman `/dashboard` pada website portfolio Anda) terlihat maksimal:

- **Profile Picture GitHub:** Unggah file `assets/source/profile-avatar.jpg`.
- **Name:** `Louis Emmanuel Ojahan Hutapea`
- **Bio Sidebar (154 karakter):**
  ```text
  Software Engineer · AI/ML, Computer Vision & Full-Stack. Building measurable deep learning models (U-Net, RT-DETR, Swin) & web/mobile apps. AWS Certified.
  ```
- **Location:** `West Java, Indonesia`
- **Website:** *(isi setelah portfolio live)*
- **Rekomendasi 6 Pinned Repositories:**
  1. `App-BananaLeaf-Diseases-Detection` (Flutter + U-Net + Gemini AI)
  2. `E-Arsip-Samsat-Banda-Aceh` (PHP/MySQL portal arsip SAMSAT)
  3. `Eksperimen_SML_Louis-Hutapea` (Eksperimen MLflow / SML)
  4. `Workflow-CI` (CI/CD pipeline untuk MLflow Project)
  5. *(Tambahkan setelah publik)* `UNetSeg` / `DepthLearn.iD` / `Glaucoma-RT-DETR`
  6. `beijing-air-quality-analysis` atau repo portfolio website Anda

---

## 5. Rebuild Aset Visual (Jika Ingin Ubah Teks/Foto di Masa Depan)

- Ganti foto di `assets/source/profile-avatar.jpg` atau edit teks di `scripts/build_profile_assets.py`.
- Jalankan ulang:
  ```powershell
  python scripts/build_profile_assets.py
  ```
