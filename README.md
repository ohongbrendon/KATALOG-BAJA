# Katalog Profil Baja Indonesia — mesin pencari

Mesin pencari offline untuk profil baja: WF/IWF, H-Beam, I-Beam, profil T (CT), kanal UNP, kanal C (CNP),
siku sama kaki dan tidak sama kaki, pipa (STK/SNI 0068, SCH 40, galvanis medium) dan hollow (SHS/RHS).
Ada 443 profil, masing-masing dengan standar acuan dan referensi katalog vendor.

## Cek batang tarik / tekan (SNI 1729:2020)

Panel kiri → **Cek batang**: pilih Tarik/Tekan, isi bentang L, K, mutu baja (dan U untuk tarik).
Tabel mendapat kolom **KL/r**, **L maks** (bentang terpanjang yang masih memenuhi batas
kelangsingan) dan **φTn/φPn**; isi Tu/Pu perlu untuk menampilkan rasio dan menyaring profil
yang kuat, diurutkan dari yang teringan.

- r = r minimum (rv untuk siku). Batas KL/r default 200 dan bisa diubah (SNI 1729 D1 mengizinkan L/r ≤ 300 untuk batang tarik).
  Nilai yang melebihi batas atau tidak kuat ditulis **merah**.
- Tarik: φTn = min(0,9·fy·Ag ; 0,75·fu·U·Ag); lubang baut belum dikurangi (An = Ag).
- Tekan: tekuk lentur pasal E3. Tekuk lokal elemen langsing (E7) dan tekuk torsi /
  lentur-torsi (E4) belum dihitung, jadi siku tunggal, CNP dan profil T perlu dicek terpisah.

## Tab Tulangan Beton

**Simulasi penampang balok:** gambar penampang mengikuti b, selimut dan Ø sengkang dari parameter;
tinggi h = 1,5·b bila tidak diisi. Isi jumlah dan diameter tulangan atas/bawah; batang disusun per
lapis sesuai jumlah maksimum per lapis, jarak antar lapis maks(25; db) (SNI 2847:2019 25.2.2).
Ringkasan menampilkan As, jumlah lapis, jarak bersih aktual vs syarat, tinggi efektif d dan ρ.
Tombol **gambar ↑** di tabel pilihan As perlu memindahkan susunan itu ke gambar.

Tab ini dibuat sesuai **Tabel Penulangan.xlsx**. Hasil hitungannya sudah dicek sama untuk 791 sel. Parameternya bisa diubah langsung di halaman:

- **Berat & luas per diameter**: P6 sampai D50, dalam kg/m, kg per batang, dan batang per ton. Ada juga kalkulator berat (Ø × jumlah × panjang).
- **Luas tulangan longitudinal** n·¼πd²: isi *As perlu*, lalu kombinasi yang memenuhi ditandai. Pilihan teringan yang muat satu lapis di lebar b juga ditampilkan.
- **Jumlah tulangan maksimum per lapis** ⌊(b − 2(selimut+Øs) + s)/(s+db)⌋, dengan cek jarak bersih SNI 2847:2019 25.2.1.
- **Sengkang Av/s**: isi *Av/s perlu* untuk mendapat jarak maksimum per diameter dan jumlah kaki.
- **Tulangan pelat** As per meter dan kg/m².
- Tombol "Salin ke Excel" menyalin tabel sebagai teks bertab.
- Berkas `data/tulangan_berat.csv` berisi tabel berat per diameter.

## Cara pakai

- **Buka `index.html`** di browser (dobel-klik). Tidak perlu internet atau server.
  - Contoh kueri: `WF 300x150`, `H 200`, `siku 50x5`, `UNP 150`, `C 125x50x20x2,3`, `pipa 4"`,
    `pipa 1 1/2 inch sch40`, `dn50`, `hollow 100x50`, `krakatau siku 50`.
  - **Syarat minimum** (Ix, Sx, Zx, r, A): hasil diurutkan dari yang teringan. Baris pertama adalah
    profil paling ekonomis yang memenuhi syarat.
  - Klik baris untuk melihat gambar penampang, properti lengkap, standar, dan tautan katalog vendor.
  - Tombol "Unduh CSV" mengekspor hasil yang sedang ditampilkan.
- **Terminal**: `python cari.py WF 300x150`, atau `python cari.py wf --zx 800`.
- **Data mentah**: `data/katalog_baja.json` dan `data/katalog_baja.csv` (pemisah `;`, desimal koma, untuk Excel).

## Struktur

| File | Isi |
|---|---|
| `data_profil.py` | Tabel dimensi standar, daftar standar (SNI/JIS/ASTM/BS), referensi vendor |
| `geometri.py` | Hitung properti penampang dari poligon: A, I, S, Z plastis, sumbu utama |
| `build.py` | Membangun `index.html`, JSON, dan CSV dari `template.html` |
| `test_verifikasi.py` | Membandingkan hasil hitungan dengan nilai tabel katalog |
| `cari.py` | Pencarian lewat terminal |

Untuk menambah ukuran, tambahkan baris di `data_profil.py`, lalu jalankan `python build.py` dan `python test_verifikasi.py`.

## Metode & ketelitian

- Properti tidak diketik dari katalog. Semuanya dihitung dari geometri, sudah termasuk jari-jari sudut, kemiringan sayap
  (I-beam 14%, UNP ±8,5%), dan sudut hollow (EN 10219). Massa jenis ρ = 7850 kg/m³.
- Hasilnya sudah dicocokkan dengan nilai tabel JIS/Gunung Garuda pada 21 profil acuan + 1 pipa, dengan selisih umumnya < 0,5% dan paling besar 1,1% (lihat `test_verifikasi.py`).
- J dan Cw memakai rumus pendekatan dinding tipis.
- Ketersediaan ukuran, tebal aktual (terutama CNP dan hollow tipis), dan mutu baja harus dikonfirmasi ke pabrik
  atau distributor sebelum dipakai untuk desain atau pengadaan.
