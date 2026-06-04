# hash_table.py

# Hash Table implementation using chaining
class HashTable:

    # Constructor
    def __init__(self, size=10):

        # Number of buckets
        self.size = size

        # Create empty buckets
        self.table = [[] for _ in range(size)]

    # Hash function
    def hash_function(self, key):

        return hash(key) % self.size

    # Insert a key-value pair
    def insert(self, key, value):

        index = self.hash_function(key)

        # Update value if key already exists
        for pair in self.table[index]:

            if pair[0] == key:
                pair[1] = value
                return

        # Add new key-value pair
        self.table[index].append([key, value])

    # Search for a key
    def search(self, key):

        index = self.hash_function(key)

        for pair in self.table[index]:

            if pair[0] == key:
                return pair[1]

        return None

    # Delete a key-value pair
    def delete(self, key):

        index = self.hash_function(key)

        bucket = self.table[index]

        for i in range(len(bucket)):

            if bucket[i][0] == key:
                bucket.pop(i)
                return True

        return False

    # Display contents of hash table
    def display(self):

        for i, bucket in enumerate(self.table):
            print(f"Bucket {i}: {bucket}")


# Test program
if __name__ == "__main__":

    ht = HashTable()

    print("Inserting records...")

    ht.insert("Alice", 90)
    ht.insert("Bob", 85)
    ht.insert("Charlie", 95)

    print("\nHash Table Contents:")
    ht.display()

    print("\nSearching for Alice:")
    print(ht.search("Alice"))

    print("\nDeleting Bob...")
    ht.delete("Bob")

    print("\nUpdated Hash Table:")
    ht.display()