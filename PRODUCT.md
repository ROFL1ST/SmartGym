# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

React (Vite + TypeScript + Tailwind CSS) di FE/, Express (TypeScript) di BE/, Supabase (PostgreSQL + Auth), terhubung ke dua AI microservice di Render (Nutrition AI dan Workout AI).

## Users

Mahasiswa dan pekerja muda (pemula hingga menengah) yang ingin menjaga pola makan dan kebugaran, namun lokasi latihannya fleksibel antara di rumah/kos (alat terbatas) dan sesekali pergi ke gym. Audiens evaluasi: juri Techcomfest 2027.

## Product Purpose

SmartGym membantu pengguna menyusun rencana makan harian (sarapan, makan siang, makan malam) dan rencana latihan mingguan yang adaptif terhadap data tubuh, target kebugaran, lokasi latihan harian (rumah vs gym), serta alat rumah yang dimiliki, lengkap dengan check-in harian dan pemantauan progres berat badan.

## Positioning

Menyatukan dua AI microservice terpisah (klasifikasi target nutrisi dan generator jadwal workout berbasis riwayat latihan) dengan penyesuaian lokasi harian (alat rumah vs gym) serta katalog makanan lokal Indonesia dalam satu web app terpadu.

## Operating Context

Digunakan harian via desktop maupun mobile web dalam Bahasa Indonesia. Alur: Landing Page singkat untuk presentasi juri Techcomfest 2027 -> Login/Register -> App (Dashboard, Meal Plan, Workout, Progress, Profil). Timeline pengembangan < 1 bulan.

## Capabilities and Constraints

- Profil pengguna: umur, gender, tinggi badan (cm), berat badan (kg), fitness level (`easy | medium | intermediate`), fitness goal (`gain | lose | healthy`), tingkat aktivitas, preferensi/pantangan makan, daftar alat rumah.
- Integrasi live Nutrition AI (`https://smartgymnutrition-api.onrender.com/predict`) untuk klasifikasi `Defisit (Fat Loss)` / `Maintenance` / `Surplus (Bulking)` + probabilitas; BE menghitung target kalori & makro (Mifflin-St Jeor) dan menyusun menu Sarapan/Makan Siang/Makan Malam dari katalog makanan Indonesia di Supabase (termasuk regenerate & swap per waktu makan).
- Integrasi live Workout AI (`https://smartgym-ai-workout.onrender.com/generate-workout-plan`) untuk jadwal 7 hari dengan feedback loop `workout_histories`; BE melakukan filter dan substitusi gerakan sesuai toggle harian `home` (alat rumah) vs `gym`.
- Setiap latihan di jadwal workout menampilkan visual gerakan latihan dan peta otot target (anatomical muscle highlight) agar pengguna langsung memahami gerakan dan otot yang dilatih.
- Daily Check-in (checklist makan & latihan), log berat badan, dan grafik progres.
- Kendala teknis: Render free-tier cold start (~34 detik) sehingga perlu timeout 60 detik, warm-up ping, dan caching jadwal di Supabase.
- Belum ditetapkan: aset logo final (menggunakan wordmark tipografi sebagai placeholder jujur).

## Brand Commitments

Nama produk `SmartGym`; bahasa UI Bahasa Indonesia; belum memiliki logo grafis (pakai wordmark tipografi); dilarang memfabrikasi statistik pengguna, testimoni, atau klaim tak berbukti.

## Evidence on Hand

Dua live AI microservice di Render (`smartgymnutrition-api.onrender.com`, `smartgym-ai-workout.onrender.com`). Belum ada pengguna produksi, testimoni, atau metrik nyata.

## Product Principles

1. Keputusan harian dalam satu pandang (makan apa dan latihan apa hari ini).
2. Jujur pada data tanpa angka fiktif.
3. Adaptif tanpa hambatan (toggle rumah/gym dan swap menu instan).
4. Tahan demo melalui caching DB dan status loading/error yang jelas.

## Accessibility & Inclusion

WCAG AA contrast, navigasi keyboard penuh, indikator fokus terlihat, tap target mobile minimal 44px.
