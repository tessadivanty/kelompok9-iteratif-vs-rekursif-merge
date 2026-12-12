# Penggabungan Antrean Pasien: Merge Iteratif vs Rekursif

Tugas Besar Analisis Kompleksitas Algoritma, Kelompok 9.

Program ini menggabungkan dua antrean pasien (Antrean A dan Antrean B), masing-masing terurut
menurut waktu kedatangan, menjadi satu antrean terurut. Program menyimpan antrean sebagai
**linked list** dan menggabungkannya dengan dua cara:

- **Iteratif** (`merge_iterative`): perulangan `while` dengan node dummy.
- **Rekursif** (`merge_recursive`): fungsi memanggil dirinya sendiri untuk tiap node.

Program lalu membandingkan hasil kedua cara (harus sama) dan waktu eksekusinya.

---

## Isi Folder

| File | Fungsi |
|---|---|
| `algorithm.py` | Class `Node` serta fungsi `merge_iterative`, `merge_recursive`, dan fungsi bantu (`copy_queue`, `same_queue`, `queue_to_list`, `print_queue`) |
| `data_generate.py` | Membuat antrean pasien acak (jam 08:00 sampai 17:00, ID pasien, dan poli) |
| `main.py` | Demo singkat di terminal: 5 pasien per antrean, merge dengan kedua cara, lalu bandingkan hasilnya |
| `gui.py` | Aplikasi GUI (Tkinter) untuk generate data, menjalankan merge, dan menguji waktu |
| `benchmark.py` | Menguji running time pada 4 skenario data, lalu menyimpan hasilnya ke CSV dan grafik PNG |
| `visualization.py` | Fungsi pembuat grafik (matplotlib) yang dipakai `benchmark.py` |
| `requirements.txt` | Daftar library yang perlu diinstal |

---

## Persiapan

### 1. Cek Python

Kamu butuh **Python 3.8 atau lebih baru**. Cek versinya:

```bash
python --version
```

> Di macOS/Linux, kalau `python` tidak dikenali, gunakan `python3` (dan `pip3`).

### 2. Clone repository

```bash
git clone https://github.com/tessadivanty/kelompok9-iteratif-vs-rekursif-merge.git
cd kelompok9-iteratif-vs-rekursif-merge
```

Kalau foldernya sudah ada di komputermu, buka terminal di folder project.

### 3. (Opsional, disarankan) Buat virtual environment

```bash
python -m venv .venv
```

Aktifkan:

- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
- **Windows (CMD):** `.venv\Scripts\activate.bat`
- **macOS/Linux:** `source .venv/bin/activate`

> Kalau PowerShell menolak menjalankan script, jalankan dulu
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, lalu coba aktifkan lagi.

### 4. Instal library

```bash
pip install -r requirements.txt
```

Perintah ini menginstal **matplotlib**, satu-satunya library tambahan (untuk `benchmark.py`).
GUI memakai **Tkinter**, yang ikut terpasang bersama Python di Windows dan macOS. Di Linux,
kalau muncul error `No module named 'tkinter'`, instal paketnya dengan `sudo apt install python3-tk`.

---

## Cara Menjalankan

Jalankan semua perintah dari **folder project** (folder yang berisi `main.py`).

### A. Demo di terminal (`main.py`)

```bash
python main.py
```

Program ini:
1. Membuat 5 pasien acak di Antrean A dan 5 pasien di Antrean B.
2. Menampilkan kedua antrean.
3. Menggabungkan keduanya dengan cara iteratif dan rekursif.
4. Menampilkan hasil merge dan memeriksa apakah kedua hasil **sama**.

Datanya acak, jadi kamu akan melihat antrean yang berbeda tiap kali menjalankannya.

### B. Aplikasi GUI (`gui.py`)

Kalau baru pertama mencoba, mulai dari sini.

```bash
python gui.py
```

1. **Pengaturan Data Antrean:** isi jumlah pasien Antrean A dan B (maksimal 541 per antrean),
   lalu klik **Generate Data**.
2. Klik **Merge Iterative**, **Merge Recursive**, atau **Merge Keduanya & Bandingkan**.
3. Lihat hasilnya di tab:
   - **Data Antrean:** isi Antrean A dan B sebelum digabung.
   - **Hasil Merge:** antrean hasil gabungan beserta status apakah hasil iteratif dan rekursif sama.
   - **Bentuk List:** hasil merge dalam bentuk list Python.
   - **Analisis Waktu:** atur rentang n (`dari`, `sampai`, `langkah`) dan jumlah `pengulangan`,
     lalu klik **Jalankan Pengujian**. GUI mengisi tabel dan grafik satu ukuran demi satu ukuran.
4. Klik **Reset** untuk mengosongkan semuanya.

### C. Benchmark lengkap (`benchmark.py`)

```bash
python benchmark.py
```

Benchmark menguji ukuran 1 sampai 10.000 pasien per antrean dengan 20 pengulangan,
pada 4 skenario:

| Skenario | Keterangan |
|---|---|
| `acak` | Waktu A dan B acak, panjangnya sama |
| `selang_seling` | A dan B bergantian (kasus terburuk) |
| `a_lebih_awal` | Semua pasien A datang lebih awal dari B (kasus terbaik) |
| `beda_panjang` | A panjang, B hanya 1 pasien yang datang paling awal (kasus terbaik) |

Tunggu sekitar 10 detik (bisa lebih lama di komputer lain). Program menyimpan hasilnya di folder `results/`:

- `results/benchmark.csv`: tabel waktu semua skenario
- `results/grafik_<skenario>.png`: grafik iteratif vs rekursif untuk tiap skenario

Untuk mengganti ukuran data, skenario, jumlah pengulangan, atau memilih median daripada
rata-rata, ubah konstanta di bagian atas `benchmark.py`: `DAFTAR_UKURAN`, `DAFTAR_SKENARIO`,
`JUMLAH_ULANG`, dan `GUNAKAN_MEDIAN`.

---

## Catatan Penting

- **Tulis waktu dalam format `hh:mm` dengan angka 0 di depan** (contoh `08:05`, bukan `8:5`).
  Kode membandingkan waktu sebagai string, jadi kode akan menganggap `9:00` lebih besar dari `10:00`.
  `data_generate.py` sudah menghasilkan format yang benar.
- **Batas rekursi:** merge rekursif memanggil dirinya sekali per node, dan Python membatasi
  kedalaman rekursi di 1000. Di GUI, kamu akan melihat **"Rec. gagal"** pada tab **Analisis Waktu**
  kalau total pasien A + B mendekati 1000 (misalnya 500 + 500). Isi kolom `sampai` dengan 450 untuk
  menghindarinya. `benchmark.py` menaikkan batas ini sebelum menguji.
- **Merge mengubah antrean asli:** kedua fungsi merge menyambung ulang node yang sudah ada.
  Kalau kamu mau memakai antrean yang sama dua kali, salin dulu dengan `copy_queue`.

## Kompleksitas

Pada kasus terburuk:

| | Waktu | Memori tambahan |
|---|---|---|
| Iteratif | O(n + m) | O(1) |
| Rekursif | O(n + m) | O(n + m) untuk call stack |

`n` dan `m` adalah jumlah pasien di Antrean A dan B.

---

## Troubleshooting

| Masalah | Solusi |
|---|---|
| `'python' is not recognized ...` | Windows tidak menemukan Python di PATH. Instal ulang Python dan centang **Add Python to PATH**, atau coba `py main.py` |
| `ModuleNotFoundError: No module named 'matplotlib'` | Jalankan `pip install -r requirements.txt` (aktifkan venv dulu kalau kamu memakainya) |
| `ModuleNotFoundError: No module named 'algorithm'` | Pindah ke folder project dengan `cd`, lalu jalankan ulang |
| `No module named 'tkinter'` (Linux) | `sudo apt install python3-tk` |
| GUI terasa lambat saat "Jalankan Pengujian" | Kecilkan rentang n atau jumlah pengulangan |
