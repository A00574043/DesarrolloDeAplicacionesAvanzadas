# Implementación de hash table

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = [None] * size
    
    def _hash(self, key):
        return hash(key) % self.size
    
    def insert(self, key, value):
        index = self._hash(key)
        if self.table[index] is None:
            self.table[index] = [(key, value)]
        else:
            for i, (k, v) in enumerate(self.table[index]):
                if k == key:
                    self.table[index][i] = (key, value)
                    return
            self.table[index].append((key, value))

    def delete(self, key):
        index = self._hash(key)
        if self.table[index] is not None:
            for i, (k, v) in enumerate(self.table[index]):
                if k == key:
                    del self.table[index][i]
                    print(f"Deleted key: {key}")
                    return
        print(f"Key {key} not found. Cannot delete.")

    def search(self, key):
        index = self._hash(key)
        if self.table[index] is not None:
            for k, v in self.table[index]:
                if k == key:
                    print(f"Value for key {key}: {v}")
                    return
        print(f"Key {key} not found.")

    def display(self):
        if all(bucket is None for bucket in self.table):
            print("Hash table is empty.")
        else: 
            print("Hash Table:")
            for i, bucket in enumerate(self.table):
                if bucket is not None:
                    for key, value in bucket:
                        print(f"Index {i}: {key} => {value}")

mainhash = HashTable(10)
option = input(" 1 to insert a key-value pair into the hash table \n 2 to delete a key from the hash table \n 3 to search for a key in the hash table \n 4 to display the hash table \n 5 to exit \n")
while option != "5":
    if option == "1":
        key = input("Enter a key to insert into the hash table: ")
        value = input("Enter a value for the key: ")
        mainhash.insert(key, value)
    elif option == "2":
        key = input("Enter a key to delete from the hash table: ")
        mainhash.delete(key)
    elif option == "3":
        key = input("Enter a key to search for in the hash table: ")
        mainhash.search(key)
    elif option == "4":
        mainhash.display()
    else:
        print("Invalid option. Please try again.")
    option = input(" 1 to insert a key-value pair into the hash table \n 2 to delete a key from the hash table \n 3 to search for a key in the hash table \n 4 to display the hash table \n 5 to exit \n")
print("Exiting the program...")