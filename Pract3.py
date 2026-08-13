class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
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

    def delete(self, data):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == data:
            self.head = self.head.next
            print("Element deleted")
            return

        temp = self.head

        while temp.next and temp.next.data != data:
            temp = temp.next

        if temp.next is None:
            print("Element not found")
        else:
            temp.next = temp.next.next
            print("Element deleted")

    def display(self):
        if self.head is None:
            print("List is empty")
            return

        temp = self.head

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


list1 = LinkedList()

while True:
    print("\n===== SINGLY LINKED LIST =====")
    print("1. Insert")
    print("2. Delete")
    print("3. Traverse")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        data = input("Enter element: ")
        list1.insert(data)
        print("Element inserted")

    elif choice == "2":
        data = input("Enter element to delete: ")
        list1.delete(data)

    elif choice == "3":
        list1.display()

    elif choice == "4":
        print("Program ended")
        break

    else:
        print("Invalid choice")
