# algoritma iteratif sama rekursif 

class Node:
    def __init__(self, waktu, id_pasien, id_poli="-"):
        self.waktu = waktu
        self.id_pasien = id_pasien
        self.id_poli = id_poli
        self.next = None

def merge_iterative(queue_a, queue_b):
    dummy = Node(0, "DUMMY")
    current = dummy

    while queue_a is not None and queue_b is not None:
        # format waktu harus "hh:mm" dengan angka 0 di depan agar perbandingan str sesuai
        if queue_a.waktu <= queue_b.waktu:
            current.next = queue_a
            queue_a = queue_a.next
        else:
            current.next = queue_b
            queue_b = queue_b.next

        current = current.next

    if queue_a is not None:
        current.next = queue_a
    else:
        current.next = queue_b

    return dummy.next


def print_queue(head):
    print("ID Pasien    Waktu Kedatangan    Poli")
    print("-------------------------------------")
    current = head
    while current is not None:
        print(current.id_pasien, "        ", current.waktu, "             ", current.id_poli)
        current = current.next


def merge_recursive(queue_a, queue_b):
    if queue_a is None:
        return queue_b
    elif queue_b is None:
        return queue_a
    # format waktu harus "hh:mm" dengan angka 0 di depan agar perbandingan str sesuai
    elif queue_a.waktu <= queue_b.waktu:
        queue_a.next = merge_recursive(queue_a.next, queue_b)
        return queue_a
    else:
        queue_b.next = merge_recursive(queue_a, queue_b.next)
        return queue_b


def copy_queue(head):
    new_head = None
    current_new = None
    current = head

    while current is not None:
        node_baru = Node(current.waktu, current.id_pasien, current.id_poli)
        if new_head is None:
            new_head = node_baru
        else:
            current_new.next = node_baru

        current_new = node_baru
        current = current.next 
    return new_head


def queue_to_list(head):
    data = []
    current = head
    while current is not None:
        data.append((current.id_pasien, current.waktu, current.id_poli))
        current = current.next
    return data


# untuk pengujian/validasi
def same_queue(head_a, head_b):
    while head_a is not None and head_b is not None:
        if head_a.id_pasien != head_b.id_pasien:
            return False
        elif head_a.waktu != head_b.waktu:
            return False
        elif head_a.id_poli != head_b.id_poli:
            return False

        head_a = head_a.next
        head_b = head_b.next
    return head_a is None and head_b is None
