# algoritma iteratif sama rekursif 

class Node:
    def __init__(self, waktu, id_pasien):
        self.waktu = waktu
        self.id_pasien = id_pasien
        self.next = None

def merge_iterative(queue_a, queue_b):
    dummy = Node(0, "DUMMY")
    current = dummy

    while queue_a is not None and queue_b is not None:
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
    print("ID Pasien    Waktu Kedatangan")
    print("---------------------------")
    current = head
    while current is not None:
        print(current.id_pasien, "        ", current.waktu)
        current = current.next


def merge_recursive(queue_a, queue_b):
    if queue_a is None:
        return queue_b
    elif queue_b is None:
        return queue_a
    elif queue_a.waktu <= queue_b.waktu:
        queue_a.next = merge_recursive(queue_a.next, queue_b)
        return queue_a
    else:
        queue_b.next = merge_recursive(queue_a, queue_b.next)
        return queue_b


# untuk pengujian/validasi
def same_queue(head_a, head_b):
    while head_a is not None and head_b is not None:
        if head_a.id_pasien != head_b.id_pasien:
            return False
        elif head_a.waktu != head_b.waktu:
            return False

        head_a = head_a.next
        head_b = head_b.next
    return head_a is None and head_b is None
