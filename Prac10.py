SIZE = 10
hash_table = [None] * SIZE


def insert(key):
    index = key % SIZE

    if hash_table[index] is None:
        hash_table[index] = key
        print(f"Inserted {key} at index {index}")
    else:
        print(f"Index {index} is already occupied")


def delete(key):
    index = key % SIZE

    if hash_table[index] == key:
        hash_table[index] = None
        print(f"Deleted {key} from index {index}")
    else:
        print("Key not found")


def traverse():
    print("Hash Table:")

    for i in range(SIZE):
        if hash_table[i] is not None:
            print(f"Index {i}: {hash_table[i]}")
        else:
            print(f"Index {i}: Empty")


while True:
    print("\n1. Insert")
    print("2. Delete")
    print("3. Traverse")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter key: "))
        insert(key)

    elif choice == 2:
        key = int(input("Enter key: "))
        delete(key)

    elif choice == 3:
        traverse()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
