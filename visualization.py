# visualization.py (Anggota 3)
# Grafik perbandingan running time iterative vs recursive.
# Tampilan disamakan dengan grafik di gui.py (warna, garis putus-putus recursive,
# label sumbu).

import matplotlib.pyplot as plt

WARNA_ITER = "#2563eb"
WARNA_REC = "#dc2626"


def plot_running_time(hasil, judul, nama_file=None, skala_log=False):
    # hasil: list dictionary dari run_benchmark()
    # mengembalikan figure matplotlib (bisa ditempel ke GUI Tkinter)
    n_iteratif = []
    waktu_iteratif = []
    n_rekursif = []
    waktu_rekursif = []

    for baris in hasil:
        n_iteratif.append(baris["n_total"])
        waktu_iteratif.append(baris["iteratif_ms"])
        if baris["rekursif_ms"] is not None:
            n_rekursif.append(baris["n_total"])
            waktu_rekursif.append(baris["rekursif_ms"])

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(n_iteratif, waktu_iteratif, color=WARNA_ITER, linewidth=2,
            marker="o", markersize=5, label="Iterative")
    ax.plot(n_rekursif, waktu_rekursif, color=WARNA_REC, linewidth=2,
            linestyle="--", marker="o", markersize=5, label="Recursive")

    ax.set_title(judul)
    ax.set_xlabel("Jumlah total pasien (n = |A| + |B|)")
    ax.set_ylabel("Waktu (ms)")
    ax.grid(True, color="#eeeeee")
    ax.legend()

    if skala_log:
        ax.set_xscale("log")
        ax.set_yscale("log")

    if nama_file is not None:
        fig.savefig(nama_file, dpi=150, bbox_inches="tight")
    return fig
