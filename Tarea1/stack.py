#Implementación de stack

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if len(self.stack) > 0:
            return print(f"Popped value: {self.stack.pop()}")
        else:
            print("Stack is empty. Cannot pop a value.")

    def display(self):
        print("Stack:")
        if len(self.stack) == 0:
            print("Stack is empty.")
        else:
            for item in reversed(self.stack):
                print(item)

mainstack = Stack()
option = input(" 1 to enter a value to push onto the stack \n 2 to pop a value from the stack \n 3 to display the stack \n 4 to exit \n")

while option != "4":
    if option == "1":
        value = input("Enter a value to push onto the stack: ")
        mainstack.push(value)
    elif option == "2":
        mainstack.pop()
    elif option == "3":
        mainstack.display()
    else:
        print("Invalid option. Please try again.")
    option = input(" 1 to enter a value to push onto the stack \n 2 to pop a value from the stack \n 3 to display the stack \n 4 to exit \n")

print("Exiting the program...")


