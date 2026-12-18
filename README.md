# SmartGym

Platform web kebugaran dan nutrisi berbasis AI untuk membantu mahasiswa dan pekerja muda mengatur pola makan harian Indonesia serta jadwal latihan adaptif antara **di rumah** dan **di gym** (dikembangkan untuk kompetisi **Techcomfest 2027**).

---

## Fitur Utama

- **Profil Tubuh, Target & Inventaris Alat Rumah**
  Menghitung BMR, TDEE, dan kebutuhan makro (Mifflin-St Jeor) berdasarkan umur, gender, tinggi badan, berat badan, tingkat aktivitas, preferensi/pantangan diet, serta alat latihan yang dimiliki di rumah. Perubahan alat atau preferensi diet di halaman Profil otomatis memperbarui jadwal latihan berstatus `pending` mulai hari ini dan menyegarkan slot menu hari ini yang belum ditandai selesai.
- **Rekomendasi Menu Harian Indonesia (Nutrition AI)**
  Menggunakan microservice **Nutrition AI** untuk mengklasifikasikan mode nutrisi (`Defisit (Fat Loss)`, `Maintenance`, atau `Surplus (Bulking)`), lalu menyusun **Sarapan**, **Makan Siang**, dan **Makan Malam** dari 45 menu lokal Indonesia di Supabase lengkap dengan porsi, makro, bahan, catatan persiapan, dan foto makanan (`image_url`). Mendukung check-in makan, tukar menu per slot, dan acak ulang menu harian.
- **Jadwal Workout 7 Hari Adaptif (Workout AI)**
  Mengintegrasikan microservice **Workout AI** dengan riwayat latihan (`workout_histories`) untuk membentuk jadwal 7 hari. Pengguna dapat menekan toggle instan **Latihan di Rumah** atau **Ke Gym Hari Ini** untuk mengadaptasi alat latihan secara langsung. Setiap kartu gerakan dilengkapi peta otot target (`MuscleMap`), visual posisi `1. Awal` dan `2. Puncak` (`free-exercise-db`), tautan pencarian video form YouTube, timer istirahat bawaan, dan pencatatan beban aktual (`Beban (kg)`).
- **Pemantauan Progres & Mode Demo**
  Menyediakan ringkasan kepatuhan 7 hari, streak konsistensi, pencatatan berat badan dengan grafik tren, serta **Mode Demo** instan tanpa perlu login.

---

## Arsitektur Sistem

```mermaid
flowchart LR
  FE["Frontend (React 19 + Vite 6 + TS + Tailwind v4)"]
  BE["Backend API (Express 4 + TS)"]
  SB["Supabase (Auth + Postgres RLS)"]
  NAI["Nutrition AI (AI/nutritions-services / Render)"]
  WAI["Workout AI (AI/workout-services / Render)"]

  FE -->|"REST + Bearer JWT"| BE
  FE -->|"Supabase Auth"| SB
  BE -->|"User-scoped RLS & REST"| SB
  BE -->|"Startup auto-migrate (pg)"| SB
  BE -->|"POST /predict"| NAI
  BE -->|"POST /generate-workout-plan"| WAI
```

---

## Tech Stack

- **Frontend (`FE/`):** React `19.0.0`, Vite `6.2.0`, TypeScript `5.7.3`, Tailwind CSS `4.0.9`, React Router `7.5.0`, `@supabase/supabase-js` `2.49.1`.
- **Backend (`BE/`):** Node.js + Express `4.21.2`, TypeScript `5.7.3`, `tsx` `4.19.2`, Zod `3.24.2`, `@supabase/supabase-js` `2.49.1`, `pg`, `dotenv`, `cors`.
- **AI Services (`AI/`):** Python, FastAPI, Uvicorn, Pydantic; **Nutrition AI** memakai Keras (`smartgym_model.h5`) + NumPy (`scaler_params.json`); **Workout AI** memakai Pandas + rule-based recommendation engine (`recommendation_engine.py`, `exercise_dataset.csv`).
- **Database & Auth:** Supabase PostgreSQL dengan Row Level Security (RLS) dan Supabase Auth.
- **Media Gerakan & Makanan:** Dataset `yuhonas/free-exercise-db` (diambil runtime di client dengan caching) dan URL foto menu Indonesia terverifikasi di tabel `food_catalog`.

---

## Struktur Proyek

```text
.
├── AI/
│   ├── nutritions-services/   # FastAPI + Keras model klasifikasi mode nutrisi (app.py, smartgym_model.h5, scaler_params.json)
│   └── workout-services/      # FastAPI + Pandas rule-based workout planner (api.py, recommendation_engine.py, exercise_dataset.csv, V1/, V2/)
├── BE/
│   ├── src/
│   │   ├── __tests__/         # Unit test logika nutrisi, filter alat, dan migrasi
│   │   ├── config/            # Pembacaan env dan klien Supabase
│   │   ├── db/                # Runner auto-migrate & auto-seed idempoten (migrate.ts)
│   │   ├── middleware/        # Validasi Bearer JWT Supabase
│   │   ├── routes/            # Endpoint profile, meals, workouts, dan progress
│   │   ├── services/          # Klien AI Render, kalkulator nutrisi, filter alat rumah
│   │   ├── types/             # Definisi tipe domain backend
│   │   └── utils/             # Utilitas tanggal WIB (UTC+7)
│   ├── supabase/
│   │   ├── schema.sql         # Skema 6 tabel, RLS, dan 45 seed menu Indonesia
│   │   └── add_food_images.sql# Migrasi opsional kolom image_url untuk DB lama
│   ├── .env.example
│   └── package.json
├── FE/
│   ├── src/
│   │   ├── components/        # AppShell, ExerciseVisual, MuscleMap, Icons
│   │   ├── context/           # AuthContext (Supabase session & Mode Demo)
│   │   ├── lib/               # API client, Demo Store, exerciseMedia, Supabase client
│   │   ├── pages/             # Landing, Auth, Onboarding, Dashboard, Meals, Workouts, Progress, Profile
│   │   └── types/             # Definisi tipe frontend
│   ├── .env.example
│   └── package.json
├── PRODUCT.md
├── DESIGN.md
└── README.md
```

---

## Integrasi AI Microservices

1. **Nutrition AI (`AI/nutritions-services/`)**
   - Live Render: `https://smartgymnutrition-api.onrender.com`
   - Model klasifikasi Keras (`smartgym_model.h5`) dengan standardisasi fitur (`scaler_params.json`) dari 4 input (`tinggi_badan`, `berat_badan`, `usia`, `gender` dengan `0 = Pria`, `1 = Wanita`).
   - Endpoint: `GET /` (health check) dan `POST /predict` -> mengembalikan `prediction` (`Defisit (Fat Loss)`, `Maintenance`, `Surplus (Bulking)`), `class_index`, `probabilities`, dan `warnings` (otomatis memberi catatan jika usia di luar rentang training `18-49 tahun`).
2. **Workout AI (`AI/workout-services/`)**
   - Live Render: `https://smartgym-ai-workout.onrender.com`
   - Rule-based recommendation engine berbasis `exercise_dataset.csv` (`fitness_level` menentukan split mingguan `easy | medium | intermediate`, `fitness_goal` menentukan sets/reps/rest `gain | lose | healthy`, dengan riwayat `workout_histories`). Folder `V2/` menyimpan iterasi terbaru (`api (1).py`, `recommendation_engine (1).py`) yang menambahkan `progression_note` pada tiap latihan.
   - Endpoint: `GET /health` dan `POST /generate-workout-plan` -> mengembalikan `week_start` dan `days` (jadwal 7 hari).

**Penanganan Cold Start Render Free-Tier:**
- Timeout request diatur ke `60000 ms` (`AI_TIMEOUT_MS`), ditambah endpoint `POST /api/warmup` untuk membangunkan kedua layanan saat login atau dari halaman Profil.
- Rencana makan dan jadwal latihan disimpan di Supabase agar pemuatan harian tetap instan dari cache database.
- Tersedia fallback berbasis aturan (`fallbackNutritionPrediction` dan `fallbackWorkoutPlan`) apabila layanan AI Render belum merespons saat demo berlangsung.

---

## Konfigurasi Environment

Salin file contoh di masing-masing folder lalu isi kredensial project Supabase Anda.

### `BE/.env` (dari `BE/.env.example`)

```env
PORT=4000
CORS_ORIGIN=http://localhost:5173
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_PUBLISHABLE_KEY=your-supabase-publishable-key
# Opsional: URI Postgres dari Supabase (Connect -> Session Pooler) untuk auto-migrate & auto-seed
DATABASE_URL=
AUTO_MIGRATE=true
NUTRITION_AI_URL=https://smartgymnutrition-api.onrender.com
WORKOUT_AI_URL=https://smartgym-ai-workout.onrender.com
AI_TIMEOUT_MS=60000
```

### `FE/.env` (dari `FE/.env.example`)

```env
VITE_API_URL=http://localhost:4000
VITE_SUPABASE_URL=
VITE_SUPABASE_PUBLISHABLE_KEY=
```

---

## Cara Menjalankan Secara Lokal

### Prasyarat

- Node.js 20+ dan npm
- Python 3.10+ (opsional, jika ingin menjalankan AI services secara lokal)
- Project Supabase (URL + Publishable Key; plus Session Pooler URI jika memakai auto-migrate BE)

### 1. Setup & Jalankan Backend (`BE/`)

```bash
cd BE
npm install
# Salin .env.example ke .env dan isi kredensial Supabase + DATABASE_URL (Session Pooler)
npm run db:migrate
npm run dev
```

Saat `DATABASE_URL` terisi dan `AUTO_MIGRATE=true`, backend otomatis mengeksekusi [BE/supabase/schema.sql](BE/supabase/schema.sql) setiap kali server dijalankan. Jika tidak mengisi `DATABASE_URL`, jalankan isi [BE/supabase/schema.sql](BE/supabase/schema.sql) secara manual melalui **Supabase SQL Editor**. Server BE berjalan di `http://localhost:4000`.

### 2. Setup & Jalankan Frontend (`FE/`)

```bash
cd FE
npm install
# Salin .env.example ke .env dan isi VITE_SUPABASE_URL + VITE_SUPABASE_PUBLISHABLE_KEY
npm run dev
```

Aplikasi frontend berjalan di `http://localhost:5173`.

### 3. Menjalankan AI Services Secara Lokal (Opsional)

Secara default `BE/.env` sudah mengarah ke kedua layanan live di Render, namun keduanya juga dapat dijalankan secara lokal dari folder `AI/`:

- **Nutrition AI (`AI/nutritions-services/`, contoh port `8001`):**
  File `AI/nutritions-services/requirements.txt` saat ini masih kosong, jadi install dependensinya terlebih dahulu (`fastapi uvicorn keras tensorflow numpy pydantic`, atau backend Keras sesuai environment Anda), lalu jalankan:
  ```bash
  cd AI/nutritions-services
  uvicorn app:app --reload --port 8001
  ```
- **Workout AI (`AI/workout-services/`, contoh port `8000`):**
  ```bash
  cd AI/workout-services
  pip install -r requirements.txt
  uvicorn api:app --reload --port 8000
  ```
  Setelah berjalan, Swagger UI tersedia di `http://localhost:8000/docs`.

Bila menggunakan instance lokal, arahkan `NUTRITION_AI_URL=http://localhost:8001` dan `WORKOUT_AI_URL=http://localhost:8000` di `BE/.env`.

### Mode Demo Tanpa Login

Jika ingin mencoba seluruh fitur antarmuka secara langsung tanpa membuat akun Supabase, buka `http://localhost:5173/auth` lalu pilih **Masuk Mode Demo** (seluruh data simulasi disimpan di `localStorage`).

---

## Skema Database Supabase (RLS)

Semua tabel pengguna menggunakan Row Level Security berbasis `auth.uid() = user_id`:

- `user_profiles`: biodata tubuh, tingkat aktivitas, pantangan diet, daftar alat rumah, hasil prediksi nutrisi, dan target kalori/makro.
- `food_catalog`: katalog publik (read-only) berisi 45 menu makanan Indonesia per waktu makan beserta kalori, makro, bahan, tag diet, dan `image_url`.
- `meal_plans`: rencana makan harian per pengguna (`breakfast`, `lunch`, `dinner`) beserta status check-in.
- `schedules`: jadwal latihan harian mingguan, `location_mode` (`home` / `gym`), daftar latihan mentah AI (`raw_exercises`), latihan hasil adaptasi alat (`exercises`), serta `actual_weight_kg`.
- `workout_histories`: log sesi latihan selesai (termasuk ringkasan beban) sebagai umpan balik ke Workout AI.
- `weight_logs`: catatan berat badan harian untuk grafik progres.

---

## Endpoint API Backend

Semua endpoint `/api/*` (kecuali `/api/warmup`) membutuhkan header `Authorization: Bearer <supabase_access_token>`.

| Method | Path | Deskripsi |
| --- | --- | --- |
| `GET` | `/health` | Cek status server BE |
| `POST` | `/api/warmup` | Ping pemanasan untuk layanan Nutrition AI dan Workout AI |
| `GET` | `/api/profile` | Ambil profil pengguna saat ini |
| `PUT` | `/api/profile` | Simpan/perbarui profil, hitung ulang target nutrisi, dan sinkronkan jadwal `pending` serta menu hari ini |
| `GET` | `/api/meals` | Ambil (atau susun otomatis jika belum ada) menu makan harian |
| `POST` | `/api/meals/generate` | Acak ulang seluruh slot menu harian sesuai target kalori dan preferensi diet |
| `PATCH` | `/api/meals/:id/swap` | Tukar menu pada satu slot (`breakfast`, `lunch`, atau `dinner`) |
| `PATCH` | `/api/meals/:id/toggle` | Tandai satu slot menu selesai atau belum dimakan |
| `GET` | `/api/workouts/week` | Ambil jadwal workout 7 hari aktif |
| `POST` | `/api/workouts/generate` | Buat jadwal 7 hari baru via Workout AI (dengan fallback cadangan) |
| `PATCH` | `/api/workouts/day/:id/mode` | Ubah mode lokasi hari tertentu (`home` atau `gym`) dan adaptasikan gerakan |
| `PATCH` | `/api/workouts/day/:id/toggle-exercise` | Tandai satu gerakan selesai atau belum |
| `PATCH` | `/api/workouts/day/:id/exercise-weight` | Simpan beban aktual (`actual_weight_kg`) per gerakan |
| `POST` | `/api/workouts/day/:id/complete` | Selesaikan sesi latihan hari tersebut dan simpan ke `workout_histories` |
| `GET` | `/api/progress/summary` | Ambil ringkasan kepatuhan 7 hari, streak, dan log berat badan |
| `POST` | `/api/progress/weight` | Catat berat badan harian dan sinkronkan ke profil |

---

## Pengujian & Build

### Backend (`BE/`)

```bash
npm test
npm run typecheck
npm run build
```

### Frontend (`FE/`)

```bash
npm run typecheck
npm run build
```
