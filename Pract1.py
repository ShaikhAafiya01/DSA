class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            return "Stack is empty"
        return self.stack[-1]

    def display(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            print("Stack:", self.stack)


s = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter element: ")
        s.push(item)
        print("Element pushed")

    elif choice == "2":
        print("Popped:", s.pop())

    elif choice == "3":
        print("Top element:", s.peek())

    elif choice == "4":
        s.display()

    elif choice == "5":
        print("Program ended")
        break

    else:
        print("Invalid choice")
