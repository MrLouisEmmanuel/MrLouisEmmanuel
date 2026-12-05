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

## 2. Mengaktifkan Auto-Update Kartu Statistik SVG (GitHub Actions)

Workflow `.github/workflows/update-github-stats.yml` sudah dikonfigurasi berjalan otomatis setiap hari pukul **07:30 WIB (`00:30 UTC`)** serta bisa dipicu manual kapan saja.

1. Buka repo `MrLouisEmmanuel/MrLouisEmmanuel` di GitHub.
2. Masuk ke **Settings → Actions → General → Workflow permissions**, pilih **Read and write permissions**, lalu klik **Save**.
3. Buka tab **Actions → Update GitHub Profile Stats SVG → Run workflow** untuk sinkronisasi GraphQL pertama kali (mengisi total kontribusi 1 tahun, streak, dan matriks aktivitas 52 minggu penuh).

> **Opsional (untuk memasukkan aktivitas repo Private ke grafik kontribusi):**  
> Buat Personal Access Token (Classic) dengan scope `read:user` & `repo`, lalu simpan di **Settings → Secrets and variables → Actions** dengan nama `PROFILE_TOKEN`. Tanpa token ini pun workflow tetap berjalan lancar menggunakan `GITHUB_TOKEN` bawaan.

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
