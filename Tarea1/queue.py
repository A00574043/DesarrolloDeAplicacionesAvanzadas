#Implementación de queue

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if len(self.queue) > 0:
            print(f"Dequeued value: {self.queue.pop(0)}")
        else:
            print("Queue is empty. Cannot dequeue a value.")

    def display(self):
        print("Queue:")
        if len(self.queue) == 0:
            print("Queue is empty.")
        else:
            for item in self.queue:
                print(item)

mainqueue = Queue()
option = input(" 1 to enter a value to enqueue onto the queue \n 2 to dequeue a value from the queue \n 3 to display the queue \n 4 to exit \n")

while option != "4":
    if option == "1":
        value = input("Enter a value to enqueue onto the queue: ")
        mainqueue.enqueue(value)
    elif option == "2":
        mainqueue.dequeue()
    elif option == "3":
        mainqueue.display()
    else:
        print("Invalid option. Please try again.")
    option = input(" 1 to enter a value to enqueue onto the queue \n 2 to dequeue a value from the queue \n 3 to display the queue \n 4 to exit \n")

print("Exiting the program...")