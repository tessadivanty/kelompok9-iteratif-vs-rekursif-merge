# GUI untuk penggabungan antrean pasien (merge iterative vs recursive)
# hanya memakai fungsi yang sudah ada di algorithm.py dan data_generate.py

import time
import tkinter as tk
from tkinter import ttk, messagebox

from algorithm import (
    merge_iterative,
    merge_recursive,
    same_queue,
    copy_queue,
    queue_to_list,
)
from data_generate import generate_queue

# random.sample(range(480, 1021), jumlah) -> maksimal 541 pasien per antrean
MAKS_PASIEN = 1021 - 480

WARNA_A = "#dbeafe"
WARNA_B = "#fde2e2"
WARNA_ITER = "#2563eb"
WARNA_REC = "#dc2626"


def hitung_panjang(head):
    jumlah = 0
    while head is not None:
        jumlah += 1
        head = head.next
    return jumlah


def ukur_merge(fungsi_merge, queue_a, queue_b):
    """Menjalankan merge pada salinan antrean dan mengembalikan (hasil, waktu_ms).
    Jika terjadi RecursionError, hasil = None."""
    salinan_a = copy_queue(queue_a)
    salinan_b = copy_queue(queue_b)
    mulai = time.perf_counter()
    try:
        hasil = fungsi_merge(salinan_a, salinan_b)
    except RecursionError:
        return None, None
    selesai = time.perf_counter()
    return hasil, (selesai - mulai) * 1000


class TabelAntrean(ttk.Frame):
    """Treeview dengan judul untuk menampilkan isi linked list antrean."""

    def __init__(self, master, judul):
        super().__init__(master)
        self.label = ttk.Label(self, text=judul, style="Judul.TLabel")
        self.label.pack(anchor="w", pady=(0, 4))

        frame_tabel = ttk.Frame(self)
        frame_tabel.pack(fill="both", expand=True)

        kolom = ("no", "id", "waktu", "poli")
        self.tree = ttk.Treeview(frame_tabel, columns=kolom, show="headings", height=12)
        self.tree.heading("no", text="No")
        self.tree.heading("id", text="ID Pasien")
        self.tree.heading("waktu", text="Waktu Kedatangan")
        self.tree.heading("poli", text="Poli")
        self.tree.column("no", width=45, anchor="center", stretch=False)
        self.tree.column("id", width=80, anchor="center")
        self.tree.column("waktu", width=120, anchor="center")
        self.tree.column("poli", width=150, anchor="w")
        self.tree.tag_configure("A", background=WARNA_A)
        self.tree.tag_configure("B", background=WARNA_B)

        scroll = ttk.Scrollbar(frame_tabel, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        self.info = ttk.Label(self, text="", foreground="#555")
        self.info.pack(anchor="w", pady=(4, 0))

    def tampilkan(self, head, info=""):
        self.kosongkan()
        no = 1
        current = head
        while current is not None:
            tag = current.id_pasien[0] if current.id_pasien[:1] in ("A", "B") else ""
            self.tree.insert(
                "", "end",
                values=(no, current.id_pasien, current.waktu, current.id_poli),
                tags=(tag,),
            )
            no += 1
            current = current.next
        self.info.config(text=info)

    def kosongkan(self, info=""):
        self.tree.delete(*self.tree.get_children())
        self.info.config(text=info)


class GrafikWaktu(tk.Canvas):
    """Grafik garis sederhana (tanpa library tambahan) untuk waktu eksekusi."""

    def __init__(self, master, **kwargs):
        super().__init__(master, background="white", highlightthickness=1,
                         highlightbackground="#ccc", **kwargs)
        self.data = []
        self.bind("<Configure>", lambda e: self.gambar())

    def set_data(self, data):
        # data: list of (n_total, waktu_iter_ms, waktu_rec_ms atau None)
        self.data = data
        self.gambar()

    def gambar(self):
        self.delete("all")
        w = self.winfo_width()
        h = self.winfo_height()
        if w < 50 or h < 50:
            return

        kiri, kanan, atas, bawah = 70, 20, 30, 50
        lebar = w - kiri - kanan
        tinggi = h - atas - bawah

        self.create_text(w / 2, 14, text="Perbandingan Waktu Eksekusi Merge",
                         font=("Segoe UI", 10, "bold"))

        if not self.data:
            self.create_text(w / 2, h / 2, fill="#888",
                             text="Belum ada data. Klik \"Jalankan Pengujian\".")
            return

        n_maks = max(d[0] for d in self.data) or 1
        nilai_waktu = [d[1] for d in self.data] + [d[2] for d in self.data if d[2] is not None]
        t_maks = max(nilai_waktu) if nilai_waktu else 1
        if t_maks <= 0:
            t_maks = 1

        def x(n):
            return kiri + n / n_maks * lebar

        def y(t):
            return atas + tinggi - t / t_maks * tinggi

        # sumbu dan grid
        self.create_line(kiri, atas, kiri, atas + tinggi, fill="#333")
        self.create_line(kiri, atas + tinggi, kiri + lebar, atas + tinggi, fill="#333")
        for i in range(6):
            t = t_maks * i / 5
            yy = y(t)
            self.create_line(kiri, yy, kiri + lebar, yy, fill="#eee")
            self.create_text(kiri - 6, yy, text=f"{t:.3f}", anchor="e", font=("Segoe UI", 8))
            n = n_maks * i / 5
            xx = x(n)
            self.create_line(xx, atas + tinggi, xx, atas + tinggi + 4, fill="#333")
            self.create_text(xx, atas + tinggi + 14, text=f"{n:.0f}", font=("Segoe UI", 8))

        self.create_text(kiri + lebar / 2, h - 12,
                         text="Jumlah total pasien (n = |A| + |B|)", font=("Segoe UI", 9))
        self.create_text(14, atas + tinggi / 2, text="Waktu (ms)", angle=90,
                         font=("Segoe UI", 9))

        # garis iterative
        titik_iter = []
        for n, t_iter, _ in self.data:
            titik_iter += [x(n), y(t_iter)]
        if len(titik_iter) >= 4:
            self.create_line(*titik_iter, fill=WARNA_ITER, width=2)
        for i in range(0, len(titik_iter), 2):
            self.create_oval(titik_iter[i] - 3, titik_iter[i + 1] - 3,
                             titik_iter[i] + 3, titik_iter[i + 1] + 3,
                             fill=WARNA_ITER, outline="")

        # garis recursive (berhenti kalau RecursionError)
        titik_rec = []
        for n, _, t_rec in self.data:
            if t_rec is None:
                break
            titik_rec += [x(n), y(t_rec)]
        if len(titik_rec) >= 4:
            self.create_line(*titik_rec, fill=WARNA_REC, width=2, dash=(6, 3))
        for i in range(0, len(titik_rec), 2):
            self.create_oval(titik_rec[i] - 3, titik_rec[i + 1] - 3,
                             titik_rec[i] + 3, titik_rec[i + 1] + 3,
                             fill=WARNA_REC, outline="")

        # legenda
        lx, ly = kiri + 12, atas + 8
        self.create_rectangle(lx - 6, ly - 8, lx + 150, ly + 34, fill="white", outline="#ccc")
        self.create_line(lx, ly + 2, lx + 24, ly + 2, fill=WARNA_ITER, width=2)
        self.create_text(lx + 30, ly + 2, text="Iterative", anchor="w", font=("Segoe UI", 9))
        self.create_line(lx, ly + 22, lx + 24, ly + 22, fill=WARNA_REC, width=2, dash=(6, 3))
        self.create_text(lx + 30, ly + 22, text="Recursive", anchor="w", font=("Segoe UI", 9))


class AplikasiAntrean(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Penggabungan Antrean Pasien - Merge Iterative vs Recursive")
        self.geometry("1100x700")
        self.minsize(900, 600)

        self.queue_a = None
        self.queue_b = None
        self.hasil_iter = None
        self.hasil_rec = None
        self.rec_gagal = False

        self.atur_style()
        self.buat_panel_kontrol()
        self.buat_tab()
        self.buat_status_bar()

    # ---------- tampilan ----------
    def atur_style(self):
        style = ttk.Style(self)
        if "vista" in style.theme_names():
            style.theme_use("vista")
        elif "clam" in style.theme_names():
            style.theme_use("clam")
        style.configure("Judul.TLabel", font=("Segoe UI", 11, "bold"))
        style.configure("Besar.TLabel", font=("Segoe UI", 14, "bold"))
        style.configure("Treeview", rowheight=22)

    def buat_panel_kontrol(self):
        panel = ttk.LabelFrame(self, text="Pengaturan Data Antrean", padding=10)
        panel.pack(fill="x", padx=10, pady=(10, 5))

        ttk.Label(panel, text="Jumlah pasien Antrean A:").grid(row=0, column=0, sticky="w")
        self.var_jumlah_a = tk.IntVar(value=5)
        ttk.Spinbox(panel, from_=1, to=MAKS_PASIEN, textvariable=self.var_jumlah_a,
                    width=8).grid(row=0, column=1, padx=(5, 20))

        ttk.Label(panel, text="Jumlah pasien Antrean B:").grid(row=0, column=2, sticky="w")
        self.var_jumlah_b = tk.IntVar(value=5)
        ttk.Spinbox(panel, from_=1, to=MAKS_PASIEN, textvariable=self.var_jumlah_b,
                    width=8).grid(row=0, column=3, padx=(5, 20))

        ttk.Button(panel, text="Generate Data", command=self.generate_data).grid(
            row=0, column=4, padx=4)
        ttk.Button(panel, text="Merge Iterative", command=self.jalankan_iterative).grid(
            row=0, column=5, padx=4)
        ttk.Button(panel, text="Merge Recursive", command=self.jalankan_recursive).grid(
            row=0, column=6, padx=4)
        ttk.Button(panel, text="Merge Keduanya & Bandingkan",
                   command=self.jalankan_keduanya).grid(row=0, column=7, padx=4)
        ttk.Button(panel, text="Reset", command=self.reset).grid(row=0, column=8, padx=4)

        ttk.Label(panel, foreground="#666",
                  text=f"Maksimal {MAKS_PASIEN} pasien per antrean (jam 08:00 - 17:00, "
                       f"waktu kedatangan unik). Warna biru = Antrean A, merah muda = Antrean B."
                  ).grid(row=1, column=0, columnspan=9, sticky="w", pady=(6, 0))

    def buat_tab(self):
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=5)

        # Tab 1: data antrean
        tab_data = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab_data, text="Data Antrean")
        tab_data.columnconfigure(0, weight=1)
        tab_data.columnconfigure(1, weight=1)
        tab_data.rowconfigure(0, weight=1)
        self.tabel_a = TabelAntrean(tab_data, "Antrean A")
        self.tabel_a.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        self.tabel_b = TabelAntrean(tab_data, "Antrean B")
        self.tabel_b.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        # Tab 2: hasil merge
        tab_hasil = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab_hasil, text="Hasil Merge")
        tab_hasil.columnconfigure(0, weight=1)
        tab_hasil.columnconfigure(1, weight=1)
        tab_hasil.rowconfigure(0, weight=1)
        self.tabel_iter = TabelAntrean(tab_hasil, "Hasil Merge Iterative")
        self.tabel_iter.grid(row=0, column=0, sticky="nsew", padx=(0, 5))
        self.tabel_rec = TabelAntrean(tab_hasil, "Hasil Merge Recursive")
        self.tabel_rec.grid(row=0, column=1, sticky="nsew", padx=(5, 0))

        frame_cek = ttk.LabelFrame(tab_hasil, text="Pengecekan Hasil", padding=8)
        frame_cek.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        self.label_cek = ttk.Label(frame_cek, text="Belum ada hasil untuk dibandingkan.",
                                   style="Besar.TLabel")
        self.label_cek.pack(anchor="w")

        # Tab 3: bentuk list
        tab_list = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab_list, text="Bentuk List")
        self.teks_list = tk.Text(tab_list, wrap="word", font=("Consolas", 10))
        scroll_list = ttk.Scrollbar(tab_list, orient="vertical", command=self.teks_list.yview)
        self.teks_list.configure(yscrollcommand=scroll_list.set, state="disabled")
        self.teks_list.pack(side="left", fill="both", expand=True)
        scroll_list.pack(side="right", fill="y")

        # Tab 4: analisis waktu
        self.buat_tab_analisis()

    def buat_tab_analisis(self):
        tab = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab, text="Analisis Waktu")
        tab.columnconfigure(0, weight=3)
        tab.columnconfigure(1, weight=2)
        tab.rowconfigure(1, weight=1)

        kontrol = ttk.Frame(tab)
        kontrol.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 8))

        ttk.Label(kontrol, text="n per antrean dari").pack(side="left")
        self.var_n_awal = tk.IntVar(value=50)
        ttk.Spinbox(kontrol, from_=1, to=MAKS_PASIEN, textvariable=self.var_n_awal,
                    width=6).pack(side="left", padx=4)
        ttk.Label(kontrol, text="sampai").pack(side="left")
        self.var_n_akhir = tk.IntVar(value=MAKS_PASIEN)
        ttk.Spinbox(kontrol, from_=1, to=MAKS_PASIEN, textvariable=self.var_n_akhir,
                    width=6).pack(side="left", padx=4)
        ttk.Label(kontrol, text="langkah").pack(side="left")
        self.var_langkah = tk.IntVar(value=50)
        ttk.Spinbox(kontrol, from_=1, to=MAKS_PASIEN, textvariable=self.var_langkah,
                    width=6).pack(side="left", padx=4)
        ttk.Label(kontrol, text="pengulangan").pack(side="left")
        self.var_ulang = tk.IntVar(value=20)
        ttk.Spinbox(kontrol, from_=1, to=1000, textvariable=self.var_ulang,
                    width=6).pack(side="left", padx=4)
        self.tombol_uji = ttk.Button(kontrol, text="Jalankan Pengujian",
                                     command=self.jalankan_pengujian)
        self.tombol_uji.pack(side="left", padx=10)
        self.progress = ttk.Progressbar(kontrol, mode="determinate", length=160)
        self.progress.pack(side="left")

        self.grafik = GrafikWaktu(tab)
        self.grafik.grid(row=1, column=0, sticky="nsew", padx=(0, 8))

        frame_tabel = ttk.Frame(tab)
        frame_tabel.grid(row=1, column=1, sticky="nsew")
        kolom = ("n", "iter", "rec", "sama")
        self.tabel_uji = ttk.Treeview(frame_tabel, columns=kolom, show="headings")
        self.tabel_uji.heading("n", text="n (A+B)")
        self.tabel_uji.heading("iter", text="Iterative (ms)")
        self.tabel_uji.heading("rec", text="Recursive (ms)")
        self.tabel_uji.heading("sama", text="Hasil")
        self.tabel_uji.column("n", width=70, anchor="center")
        self.tabel_uji.column("iter", width=100, anchor="e")
        self.tabel_uji.column("rec", width=100, anchor="e")
        self.tabel_uji.column("sama", width=110, anchor="center")
        scroll = ttk.Scrollbar(frame_tabel, orient="vertical", command=self.tabel_uji.yview)
        self.tabel_uji.configure(yscrollcommand=scroll.set)
        self.tabel_uji.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        ttk.Label(tab, foreground="#666", wraplength=1000, justify="left",
                  text="Waktu adalah rata-rata dari beberapa pengulangan merge pada salinan "
                       "antrean (copy_queue), sehingga data asli tidak berubah. Kedua algoritma "
                       "berkompleksitas O(n), tetapi versi recursive memakai stack O(n) dan bisa "
                       "gagal (RecursionError) bila n melebihi batas rekursi Python."
                  ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(8, 0))

    def buat_status_bar(self):
        self.var_status = tk.StringVar(value="Silakan generate data antrean terlebih dahulu.")
        ttk.Label(self, textvariable=self.var_status, relief="sunken", anchor="w",
                  padding=(8, 3)).pack(fill="x", side="bottom")

    # ---------- helper ----------
    def ambil_angka(self, var, nama, minimum=1, maksimum=MAKS_PASIEN):
        try:
            nilai = int(var.get())
        except (tk.TclError, ValueError):
            raise ValueError(f"{nama} harus berupa angka bulat.")
        if nilai < minimum or nilai > maksimum:
            raise ValueError(f"{nama} harus di antara {minimum} dan {maksimum}.")
        return nilai

    def pastikan_ada_data(self):
        if self.queue_a is None or self.queue_b is None:
            messagebox.showwarning("Data kosong", "Generate data antrean terlebih dahulu.")
            return False
        return True

    def tulis_list(self):
        teks = []
        if self.queue_a is not None:
            teks.append("Antrean A dalam bentuk list:")
            teks.append(str(queue_to_list(self.queue_a)))
            teks.append("")
            teks.append("Antrean B dalam bentuk list:")
            teks.append(str(queue_to_list(self.queue_b)))
            teks.append("")
        if self.hasil_iter is not None:
            teks.append("Data Iterative dalam bentuk list:")
            teks.append(str(queue_to_list(self.hasil_iter)))
            teks.append("")
        if self.hasil_rec is not None:
            teks.append("Data Recursive dalam bentuk list:")
            teks.append(str(queue_to_list(self.hasil_rec)))
        self.teks_list.configure(state="normal")
        self.teks_list.delete("1.0", "end")
        self.teks_list.insert("1.0", "\n".join(teks))
        self.teks_list.configure(state="disabled")

    def perbarui_pengecekan(self):
        if self.rec_gagal:
            self.label_cek.config(text="Hasil recursive tidak tersedia (RecursionError).",
                                  foreground="#b45309")
            return
        if self.hasil_iter is None or self.hasil_rec is None:
            kurang = "recursive" if self.hasil_rec is None else "iterative"
            self.label_cek.config(text=f"Hasil {kurang} belum tersedia.", foreground="#555")
            return
        if same_queue(self.hasil_iter, self.hasil_rec):
            self.label_cek.config(text="✔ Hasil Iterative dan Recursive SAMA", foreground="#15803d")
        else:
            self.label_cek.config(text="✘ Hasil Iterative dan Recursive BERBEDA!",
                                  foreground="#b91c1c")

    # ---------- aksi ----------
    def generate_data(self):
        try:
            jumlah_a = self.ambil_angka(self.var_jumlah_a, "Jumlah pasien Antrean A")
            jumlah_b = self.ambil_angka(self.var_jumlah_b, "Jumlah pasien Antrean B")
        except ValueError as e:
            messagebox.showerror("Input tidak valid", str(e))
            return

        self.queue_a = generate_queue(jumlah_a, "A")
        self.queue_b = generate_queue(jumlah_b, "B")
        self.hasil_iter = None
        self.hasil_rec = None
        self.rec_gagal = False

        self.tabel_a.tampilkan(self.queue_a, f"{jumlah_a} pasien")
        self.tabel_b.tampilkan(self.queue_b, f"{jumlah_b} pasien")
        self.tabel_iter.kosongkan()
        self.tabel_rec.kosongkan()
        self.label_cek.config(text="Belum ada hasil untuk dibandingkan.", foreground="#555")
        self.tulis_list()
        self.notebook.select(0)
        self.var_status.set(f"Data berhasil dibuat: Antrean A = {jumlah_a} pasien, "
                            f"Antrean B = {jumlah_b} pasien.")

    def jalankan_iterative(self, pindah_tab=True):
        if not self.pastikan_ada_data():
            return None
        self.hasil_iter, waktu = ukur_merge(merge_iterative, self.queue_a, self.queue_b)
        n = hitung_panjang(self.hasil_iter)
        self.tabel_iter.tampilkan(self.hasil_iter,
                                  f"{n} pasien  |  waktu eksekusi: {waktu:.4f} ms")
        self.perbarui_pengecekan()
        self.tulis_list()
        if pindah_tab:
            self.notebook.select(1)
            self.var_status.set(f"Merge iterative selesai dalam {waktu:.4f} ms.")
        return waktu

    def jalankan_recursive(self, pindah_tab=True):
        if not self.pastikan_ada_data():
            return None
        self.hasil_rec, waktu = ukur_merge(merge_recursive, self.queue_a, self.queue_b)
        self.rec_gagal = self.hasil_rec is None
        if self.rec_gagal:
            self.tabel_rec.kosongkan("Jumlah data terlalu banyak untuk diproses secara "
                                     "recursive (RecursionError).")
            self.perbarui_pengecekan()
            self.tulis_list()
            if pindah_tab:
                self.notebook.select(1)
                self.var_status.set("Merge recursive gagal: jumlah data terlalu banyak.")
            return None
        n = hitung_panjang(self.hasil_rec)
        self.tabel_rec.tampilkan(self.hasil_rec,
                                 f"{n} pasien  |  waktu eksekusi: {waktu:.4f} ms")
        self.perbarui_pengecekan()
        self.tulis_list()
        if pindah_tab:
            self.notebook.select(1)
            self.var_status.set(f"Merge recursive selesai dalam {waktu:.4f} ms.")
        return waktu

    def jalankan_keduanya(self):
        if not self.pastikan_ada_data():
            return
        waktu_iter = self.jalankan_iterative(pindah_tab=False)
        waktu_rec = self.jalankan_recursive(pindah_tab=False)
        self.notebook.select(1)
        if waktu_rec is None:
            self.var_status.set(f"Iterative: {waktu_iter:.4f} ms  |  Recursive: gagal "
                                f"(RecursionError).")
        else:
            self.var_status.set(f"Iterative: {waktu_iter:.4f} ms  |  "
                                f"Recursive: {waktu_rec:.4f} ms")

    def reset(self):
        self.queue_a = self.queue_b = self.hasil_iter = self.hasil_rec = None
        self.rec_gagal = False
        for tabel in (self.tabel_a, self.tabel_b, self.tabel_iter, self.tabel_rec):
            tabel.kosongkan()
        self.label_cek.config(text="Belum ada hasil untuk dibandingkan.", foreground="#555")
        self.tulis_list()
        self.tabel_uji.delete(*self.tabel_uji.get_children())
        self.grafik.set_data([])
        self.progress["value"] = 0
        self.notebook.select(0)
        self.var_status.set("Data direset. Silakan generate data antrean kembali.")

    def jalankan_pengujian(self):
        try:
            n_awal = self.ambil_angka(self.var_n_awal, "n awal")
            n_akhir = self.ambil_angka(self.var_n_akhir, "n akhir")
            langkah = self.ambil_angka(self.var_langkah, "Langkah")
            ulang = self.ambil_angka(self.var_ulang, "Pengulangan", maksimum=1000)
        except ValueError as e:
            messagebox.showerror("Input tidak valid", str(e))
            return
        if n_awal > n_akhir:
            messagebox.showerror("Input tidak valid", "n awal tidak boleh lebih besar dari n akhir.")
            return

        daftar_n = list(range(n_awal, n_akhir + 1, langkah))
        if daftar_n[-1] != n_akhir:
            daftar_n.append(n_akhir)

        self.tombol_uji.config(state="disabled")
        self.tabel_uji.delete(*self.tabel_uji.get_children())
        self.progress.config(maximum=len(daftar_n), value=0)
        data = []

        for n in daftar_n:
            queue_a = generate_queue(n, "A")
            queue_b = generate_queue(n, "B")

            total_iter = 0.0
            total_rec = 0.0
            rec_gagal = False
            hasil_iter = hasil_rec = None
            for _ in range(ulang):
                hasil_iter, t_iter = ukur_merge(merge_iterative, queue_a, queue_b)
                total_iter += t_iter
                if not rec_gagal:
                    hasil_rec, t_rec = ukur_merge(merge_recursive, queue_a, queue_b)
                    if hasil_rec is None:
                        rec_gagal = True
                    else:
                        total_rec += t_rec

            rata_iter = total_iter / ulang
            rata_rec = None if rec_gagal else total_rec / ulang
            if rec_gagal:
                status = "Rec. gagal"
            elif same_queue(hasil_iter, hasil_rec):
                status = "Sama"
            else:
                status = "Berbeda!"

            data.append((2 * n, rata_iter, rata_rec))
            self.tabel_uji.insert("", "end", values=(
                2 * n,
                f"{rata_iter:.4f}",
                "-" if rata_rec is None else f"{rata_rec:.4f}",
                status,
            ))
            self.progress["value"] += 1
            self.grafik.set_data(data)
            self.var_status.set(f"Menguji n = {2 * n} ...")
            self.update()

        self.tombol_uji.config(state="normal")
        self.var_status.set(f"Pengujian selesai untuk {len(daftar_n)} ukuran data "
                            f"({ulang} pengulangan per ukuran).")


if __name__ == "__main__":
    app = AplikasiAntrean()
    app.mainloop()
