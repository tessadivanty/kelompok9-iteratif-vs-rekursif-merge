# data antrean pasien

import random
from algorithm import Node

daftar_poli = [
    "Poli Anak", 
    "Poli Penyakit Dalam", 
    "Poli Gigi", 
    "Poli Mata", 
    "Poli Kandungan"
]

def generate_queue(jumlah, kode_antrean):
    waktu_pasien = random.sample(range(480, 1021), jumlah)
    waktu_pasien.sort()

    head = None
    current = None

    for i in range(jumlah):
        total_menit = waktu_pasien[i]
        jam = total_menit // 60
        menit = total_menit % 60

        if jam < 10:
            waktu = "0" + str(jam) + ":"
        else:
            waktu = str(jam) + ":"

        if menit < 10:
            waktu = waktu + "0" + str(menit)
        else:
            waktu = waktu + str(menit)

        id_pasien = kode_antrean + str(i + 1)
        id_poli = random.choice(daftar_poli)
        node_baru = Node(waktu, id_pasien, id_poli)

        if head is None:
            head = node_baru
        else:
            current.next = node_baru

        current = node_baru
    return head
