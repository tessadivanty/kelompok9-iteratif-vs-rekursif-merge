# benchmark.py (Anggota 3)
# Mengukur running time merge_iterative vs merge_recursive.
# Dibuat searah dengan tab "Analisis Waktu" di gui.py:
#   - sumbu x = jumlah total pasien (n = |A| + |B|)
#   - waktu per ukuran = rata-rata dari beberapa pengulangan (ms)

import sys
import time
import random
import csv
import statistics
import gc

from algorithm import Node, merge_iterative, merge_recursive, same_queue

# ukuran = jumlah pasien per antrean (n total = 2 x ukuran, kecuali skenario beda_panjang)
DAFTAR_UKURAN = [1, 10, 50, 100, 250, 500, 1000, 2000, 5000, 10000]
DAFTAR_SKENARIO = ["acak", "selang_seling", "a_lebih_awal", "beda_panjang"]
JUMLAH_ULANG = 20          # sama dengan default pengulangan di GUI
GUNAKAN_MEDIAN = False     # False = rata-rata (seperti GUI), True = median

NAMA_SKENARIO = {
    "acak": "Acak (A dan B sama panjang)",
    "selang_seling": "Selang-seling (kasus terburuk)",
    "a_lebih_awal": "Semua A lebih awal dari B (kasus terbaik, sama panjang)",
    "beda_panjang": "A panjang, B 1 pasien yang datang paling awal (kasus terbaik)",
}


def bangun_antrean(daftar_waktu, kode):
    # membuat linked list dari list angka waktu yang sudah terurut
    head = None
    current = None
    for i in range(len(daftar_waktu)):
        node_baru = Node(daftar_waktu[i], kode + str(i + 1))
        if head is None:
            head = node_baru
        else:
            current.next = node_baru
        current = node_baru
    return head


def buat_data_skenario(skenario, ukuran):
    # mengembalikan (waktu_a, waktu_b), dua list angka yang sudah terurut
    if skenario == "acak":
        waktu_a = random.sample(range(0, 10 * ukuran + 10), ukuran)
        waktu_b = random.sample(range(0, 10 * ukuran + 10), ukuran)
        waktu_a.sort()
        waktu_b.sort()
    elif skenario == "selang_seling":
        waktu_a = []
        waktu_b = []
        for i in range(ukuran):
            waktu_a.append(2 * i)
            waktu_b.append(2 * i + 1)
    elif skenario == "a_lebih_awal":
        waktu_a = []
        waktu_b = []
        for i in range(ukuran):
            waktu_a.append(i)
            waktu_b.append(ukuran + i)
    elif skenario == "beda_panjang":
        waktu_a = []
        for i in range(ukuran):
            waktu_a.append(i + 10)
        waktu_b = [0]
    else:
        raise ValueError("Skenario tidak dikenal: " + skenario)
    return waktu_a, waktu_b


def ukur_waktu(fungsi_merge, waktu_a, waktu_b, jumlah_ulang):
    # waktu (ms) = rata-rata (atau median) dari beberapa pengulangan.
    # Antrean dibangun ulang di luar pengukuran karena merge mengubah
    # (menyambung ulang) node pada antrean aslinya.
    daftar_waktu = []
    for ulang in range(jumlah_ulang):
        antrean_a = bangun_antrean(waktu_a, "A")
        antrean_b = bangun_antrean(waktu_b, "B")

        # garbage collector dimatikan sebentar supaya tidak mengganggu pengukuran
        gc.disable()
        mulai = time.perf_counter()
        fungsi_merge(antrean_a, antrean_b)
        selesai = time.perf_counter()
        gc.enable()

        daftar_waktu.append((selesai - mulai) * 1000)

    if GUNAKAN_MEDIAN:
        return statistics.median(daftar_waktu)
    return sum(daftar_waktu) / len(daftar_waktu)


def cek_hasil_sama(waktu_a, waktu_b):
    # True/False kalau hasil sama/beda, None kalau rekursif kena RecursionError
    hasil_iteratif = merge_iterative(bangun_antrean(waktu_a, "A"),
                                     bangun_antrean(waktu_b, "B"))
    try:
        hasil_rekursif = merge_recursive(bangun_antrean(waktu_a, "A"),
                                         bangun_antrean(waktu_b, "B"))
    except RecursionError:
        return None
    return same_queue(hasil_iteratif, hasil_rekursif)


def naikkan_batas_rekursi(daftar_ukuran):
    # kedalaman rekursi terburuk sekitar 2 * ukuran terbesar
    batas_dibutuhkan = 2 * max(daftar_ukuran) + 1000
    if batas_dibutuhkan > 100000:
        batas_dibutuhkan = 100000
    if batas_dibutuhkan > sys.getrecursionlimit():
        sys.setrecursionlimit(batas_dibutuhkan)


def run_benchmark(daftar_ukuran, skenario, jumlah_ulang=JUMLAH_ULANG):
    # mengembalikan list dictionary, satu per ukuran input
    random.seed(42)
    naikkan_batas_rekursi(daftar_ukuran)

    hasil = []
    for ukuran in daftar_ukuran:
        waktu_a, waktu_b = buat_data_skenario(skenario, ukuran)
        n_total = len(waktu_a) + len(waktu_b)

        waktu_iteratif = ukur_waktu(merge_iterative, waktu_a, waktu_b, jumlah_ulang)

        keterangan = ""
        try:
            waktu_rekursif = ukur_waktu(merge_recursive, waktu_a, waktu_b, jumlah_ulang)
        except RecursionError:
            waktu_rekursif = None
            keterangan = "RecursionError"

        hasil_sama = cek_hasil_sama(waktu_a, waktu_b)

        baris = {
            "skenario": skenario,
            "ukuran": ukuran,
            "n_total": n_total,
            "iteratif_ms": waktu_iteratif,
            "rekursif_ms": waktu_rekursif,
            "hasil_sama": hasil_sama,
            "keterangan": keterangan,
        }
        hasil.append(baris)
    return hasil


def simpan_csv(hasil, nama_file):
    with open(nama_file, "w", newline="", encoding="utf-8") as f:
        penulis = csv.writer(f)
        penulis.writerow(["skenario", "n_per_antrean_a", "n_total", "iteratif_ms",
                          "rekursif_ms", "hasil_sama", "keterangan"])
        for baris in hasil:
            penulis.writerow([baris["skenario"], baris["ukuran"], baris["n_total"],
                              baris["iteratif_ms"], baris["rekursif_ms"],
                              baris["hasil_sama"], baris["keterangan"]])


def cetak_tabel(hasil):
    print("%10s %15s %15s %12s" % ("n (A+B)", "Iterative (ms)", "Recursive (ms)", "Hasil"))
    print("-" * 56)
    for baris in hasil:
        if baris["rekursif_ms"] is None:
            teks_rekursif = "-"
            teks_hasil = "Rec. gagal"
        else:
            teks_rekursif = "%.4f" % baris["rekursif_ms"]
            if baris["hasil_sama"]:
                teks_hasil = "Sama"
            else:
                teks_hasil = "Berbeda!"
        print("%10d %15.4f %15s %12s" % (baris["n_total"], baris["iteratif_ms"],
                                        teks_rekursif, teks_hasil))


if __name__ == "__main__":
    import os
    import matplotlib.pyplot as plt
    from visualization import plot_running_time

    os.makedirs("results", exist_ok=True)

    semua_hasil = []
    for skenario in DAFTAR_SKENARIO:
        print("\nSkenario:", NAMA_SKENARIO[skenario])
        hasil = run_benchmark(DAFTAR_UKURAN, skenario, JUMLAH_ULANG)
        cetak_tabel(hasil)
        semua_hasil.extend(hasil)

        fig = plot_running_time(hasil, NAMA_SKENARIO[skenario],
                                "results/grafik_" + skenario + ".png")
        plt.close(fig)

    simpan_csv(semua_hasil, "results/benchmark.csv")
    print("\nSelesai. Hasil tersimpan di folder results/")
