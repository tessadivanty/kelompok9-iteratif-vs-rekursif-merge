from algorithm import Node, merge_iterative, merge_recursive, print_queue, same_queue, copy_queue, queue_to_list
from data_generate import generate_queue

if __name__ == "__main__":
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
    try:
        hasil_recursive = merge_recursive(queue_a, queue_b)
    except RecursionError:
        print("Jumlah data terlalu banyak untuk di proses secara recursive")
        hasil_recursive = None

    # nampilin hasil
    print("")
    print("Hasil Merge Iterative")
    print_queue(hasil_iterative)
    print("")
    print("Hasil Merge Recursive")
    if hasil_recursive is not None:
        print_queue(hasil_recursive)

    # bandingin
    print("")
    print("Pengecekan Hasil")
    if hasil_recursive is None:
        print("Hasil recursive tidak tersedia")
    elif same_queue(hasil_iterative, hasil_recursive):
        print("Hasil Iterative dan Recursive Sama")
    else:
        print("Hasil Iterative dan Recursive Berbeda!")

    # liat dlm list
    print("")
    print("Data Iterative dalam bentuk list")
    print(queue_to_list(hasil_iterative))
    print("")
    print("Data Recursive dalam bentuk list")
    print(queue_to_list(hasil_recursive))

