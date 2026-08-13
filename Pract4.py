from colorama import Fore, Style, init

init(autoreset=True)

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

        print(Fore.GREEN + "Element inserted successfully!")

    def delete(self, data):
        if self.head is None:
            print(Fore.RED + "List is empty")
            return

        temp = self.head

        while temp and temp.data != data:
            temp = temp.next

        if temp is None:
            print(Fore.RED + "Element not found")
            return

        if temp.prev:
            temp.prev.next = temp.next
        else:
            self.head = temp.next

        if temp.next:
            temp.next.prev = temp.prev

        print(Fore.GREEN + "Element deleted successfully!")

    def forward(self):
        if self.head is None:
            print(Fore.RED + "List is empty")
            return

        temp = self.head

        print(Fore.CYAN + "Forward: ", end="")

        while temp:
            print(Fore.YELLOW + str(temp.data), end=" <-> ")
            temp = temp.next

        print(Fore.WHITE + "NULL")

    def backward(self):
        if self.head is None:
            print(Fore.RED + "List is empty")
            return

        temp = self.head

        while temp.next:
            temp = temp.next

        print(Fore.CYAN + "Backward: ", end="")

        while temp:
            print(Fore.YELLOW + str(temp.data), end=" <-> ")
            temp = temp.prev

        print(Fore.WHITE + "NULL")


dll = DoublyLinkedList()

while True:
    print(Fore.BLUE + "\n===== DOUBLY LINKED LIST =====")
    print(Fore.CYAN + "1. Insert")
    print(Fore.CYAN + "2. Delete")
    print(Fore.CYAN + "3. Forward Traversal")
    print(Fore.CYAN + "4. Backward Traversal")
    print(Fore.CYAN + "5. Exit")

    choice = input(Fore.WHITE + "Enter your choice: ")

    if choice == "1":
        data = input("Enter element: ")
        dll.insert(data)

    elif choice == "2":
        data = input("Enter element to delete: ")
        dll.delete(data)

    elif choice == "3":
        dll.forward()

    elif choice == "4":
        dll.backward()

    elif choice == "5":
        print(Fore.GREEN + "Program ended")
        break

    else:
        print(Fore.RED + "Invalid choice")
