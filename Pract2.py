class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.stack:
            return None
        return self.stack.pop()

    def peek(self):
        if not self.stack:
            return None
        return self.stack[-1]

    def display(self):
        if not self.stack:
            print("Stack is empty")
        else:
            print("Stack:", self.stack)


def delimiter_matching(expression):
    s = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}

    for ch in expression:
        if ch in "([{":
            s.push(ch)
        elif ch in ")]}":
            if s.pop() != pairs[ch]:
                return False

    return not s.stack


def prefix_to_postfix(expression):
    s = Stack()
    operators = "+-*/^"

    for ch in reversed(expression.split()):
        if ch not in operators:
            s.push(ch)
        else:
            a = s.pop()
            b = s.pop()
            s.push(a + " " + b + " " + ch)

    return s.pop()


def evaluate_postfix(expression):
    s = Stack()

    for ch in expression.split():
        if ch.isdigit():
            s.push(int(ch))
        else:
            b = s.pop()
            a = s.pop()

            if ch == '+':
                s.push(a + b)
            elif ch == '-':
                s.push(a - b)
            elif ch == '*':
                s.push(a * b)
            elif ch == '/':
                s.push(a / b)
            elif ch == '^':
                s.push(a ** b)

    return s.pop()


def undo():
    actions = Stack()

    while True:
        print("\n1. Add Action")
        print("2. Undo")
        print("3. Display Actions")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            action = input("Enter action: ")
            actions.push(action)
            print("Action added")

        elif choice == "2":
            action = actions.pop()

            if action is None:
                print("Nothing to undo")
            else:
                print("Undo:", action)

        elif choice == "3":
            actions.display()

        elif choice == "4":
            break

        else:
            print("Invalid choice")


s = Stack()

while True:
    print("\n===== STACK PROGRAM =====")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Traversal")
    print("5. Delimiter Matching")
    print("6. Prefix to Postfix")
    print("7. Evaluate Postfix")
    print("8. Undo Mechanism")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter element: ")
        s.push(item)
        print("Element inserted")

    elif choice == "2":
        item = s.pop()

        if item is None:
            print("Stack is empty")
        else:
            print("Deleted element:", item)

    elif choice == "3":
        item = s.peek()

        if item is None:
            print("Stack is empty")
        else:
            print("Top element:", item)

    elif choice == "4":
        s.display()

    elif choice == "5":
        expression = input("Enter expression: ")

        if delimiter_matching(expression):
            print("Delimiters are balanced")
        else:
            print("Delimiters are not balanced")

    elif choice == "6":
        expression = input("Enter prefix expression: ")
        print("Postfix:", prefix_to_postfix(expression))

    elif choice == "7":
        expression = input("Enter postfix expression: ")
        print("Result:", evaluate_postfix(expression))

    elif choice == "8":
        undo()

    elif choice == "9":
        print("Program ended")
        break

    else:
        print("Invalid choice")
