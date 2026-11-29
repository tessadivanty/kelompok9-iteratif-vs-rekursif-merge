from algorithm import Node, merge_iterative, merge_recursive, print_queue, same_queue
from data_generate import generate_queue

def copy_queue(head):
    new_head = None
    current_new = None
    current = head

    while current is not None:
        node_baru = Node(current.waktu, current.id_pasien)
        if new_head is None:
            new_head = node_baru
        else:
            current_new.next = node_baru

        current_new = node_baru
        current = current.next 
    return new_head


# membuat antrean A B
queue_a = generate_queue(5, "A")
queue_b = generate_queue(5, "B")

# nampilin antrean 
print("Antrean A:")
print_queue(queue_a)
print("\nAntrean B:")
print_queue(queue_b)

# nyalin antrean untuk iter
queue_a_copy = copy_queue(queue_a)
queue_b_copy = copy_queue(queue_b)

# iterative
hasil_iterative = merge_iterative(queue_a_copy, queue_b_copy)

# recursive
hasil_recursive = merge_recursive(queue_a, queue_b)

# nampilin hasil
print("")
print("Hasil Merge Iterative")
print_queue(hasil_iterative)
print("")
print("Hasil Merge Recursive")
print_queue(hasil_recursive)

# bandingin
print("")
print("Pengecekan Hasil")
if same_queue(hasil_iterative, hasil_recursive):
    print("Hasil Iterative dan Recursive Sama")
else:
    print("Hasil Iterative dan Recursive Berbeda!")