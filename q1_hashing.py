# q1_hashing.py

import time
from dataclasses import dataclass
from typing import Optional, Any, List


# Linked list for bucket
class Node:
    def __init__(self, key: str, value: Any, nxt: Optional["Node"] = None):
        self.key = key
        self.value = value
        self.next = nxt


class LinkedList:
    def __init__(self):
        self.head: Optional[Node] = None

    def insert(self, key: str, value: Any):
        # Insert/update: if key exists replace value, else push front
        node = self.head
        while node:
            if node.key == key:
                node.value = value
                return
            node = node.next
        self.head = Node(key, value, self.head)

    def find(self, key: str) -> Optional[Any]:
        node = self.head
        while node:
            if node.key == key:
                return node.value
            node = node.next
        return None

    def delete(self, key: str) -> bool:
        prev = None
        node = self.head
        while node:
            if node.key == key:
                if prev:
                    prev.next = node.next
                else:
                    self.head = node.next
                return True
            prev, node = node, node.next
        return False

    def items(self):
        node = self.head
        while node:
            yield (node.key, node.value)
            node = node.next


# Hash table (separate chaining)
class HashTable:
    def __init__(self, size: int = 53):
        self.size = size
        self.buckets: List[LinkedList] = [LinkedList() for _ in range(size)]

    def _hash(self, key: str) -> int:
        # Simple polynomial rolling hash
        h = 0
        p = 31
        for ch in key:
            h = (h * p + ord(ch)) % self.size
        return h

    def insert(self, key: str, value: Any):
        idx = self._hash(key)
        self.buckets[idx].insert(key, value)

    def search(self, key: str) -> Optional[Any]:
        idx = self._hash(key)
        return self.buckets[idx].find(key)

    def delete(self, key: str) -> bool:
        idx = self._hash(key)
        return self.buckets[idx].delete(key)

    def all_items(self):
        for bucket in self.buckets:
            for k, v in bucket.items():
                yield (k, v)


# Product entity
@dataclass
class BabyProduct:
    product_id: str
    name: str
    category: str
    stock: int
    price: float
    age_range_months: Optional[str] = None

    def __str__(self):
        return (f"[{self.product_id}] {self.name} | {self.category} | "
                f"Stock: {self.stock} | RM{self.price:.2f} | Age: {self.age_range_months or 'N/A'}")


# Sample inventory setup
def create_sample_inventory():
    ht = HashTable(size=101)
    arr = []
    samples = [
        BabyProduct("P001", "Baby Bottle", "Feeding", 30, 29.90, "0-12"),
        BabyProduct("P002", "Diapers Pack", "Nappy", 120, 59.50, "0-24"),
        BabyProduct("P003", "Baby Soap", "Bath", 50, 9.90, "0+"),
        BabyProduct("P004", "Stroller", "Transport", 10, 399.00, "6+"),
        BabyProduct("P005", "Pacifier", "Soothing", 45, 5.50, "0-12"),
    ]
    for p in samples:
        ht.insert(p.product_id, p)
        arr.append(p)
    return ht, arr


# CLI Interface
def cli_inventory():
    ht, arr = create_sample_inventory()
    while True:
        print("\n" + "*" * 55)
        print("👶 Welcome to BabyCare Inventory Management System")
        print("*" * 55)
        print("1. View all products")
        print("2. Search for a product")
        print("3. Insert new product")
        print("4. Performance test (HashTable vs Array)")
        print("0. Quit")
        print("*" * 55)
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            print("=" * 57)
            print("               🧸 All Products in Inventory")
            print("=" * 57)
            print(f"{'ID':<7} | {'Name':<15} | {'Category':<10} | {'Stock':>5} | {'Price':>8} | {'Age':<5}")
            print("-" * 57)
            count = 0
            for _, v in ht.all_items():
                print(f"{v.product_id:<7} | {v.name:<15} | {v.category:<10} | {v.stock:>5} | "
                      f"RM{v.price:>7.2f} | {v.age_range_months or 'N/A':<5}")
                count += 1
            print("-" * 57)
            print(f"Total Products: {count}")

        elif choice == '2':
            pid = input("\nEnter Product ID to search: ").strip()
            t0 = time.perf_counter_ns()
            res_ht = ht.search(pid)
            t1 = time.perf_counter_ns()

            t2 = time.perf_counter_ns()
            res_arr = next((p for p in arr if p.product_id == pid), None)
            t3 = time.perf_counter_ns()

            print("\n🔍 Search Results:")
            print(f"HashTable search time: {t1 - t0} ns")
            print(f"Array linear search time: {t3 - t2} ns")
            print("\nResult (HashTable):", res_ht or "❌ NOT FOUND")
            print("Result (Array)   :", res_arr or "❌ NOT FOUND")

        elif choice == '3':
            pid = input("Product ID: ").strip()
            name = input("Name: ").strip()
            category = input("Category: ").strip()
            stock = int(input("Stock qty: ").strip())
            price = float(input("Price (RM): ").strip())
            age = input("Age range (e.g. 0-12) or leave blank: ").strip() or None
            p = BabyProduct(pid, name, category, stock, price, age)
            ht.insert(pid, p)
            arr.append(p)
            print("✅ Product inserted successfully!")

        elif choice == '4':
            performance_test(ht, arr)

        elif choice == '0':
            print("\nThank you for using BabyCare Inventory System. 👋")
            break
        else:
            print("⚠️ Invalid choice, please try again.")


# Performance experiment
def performance_test(ht: HashTable, arr: List[BabyProduct], rounds: int = 1000):
    import random, statistics
    N = 5000
    for i in range(6, N + 1):
        pid = f"P{i:05d}"
        p = BabyProduct(pid, f"Item{i}", "Misc", random.randint(1, 100), round(random.uniform(1, 500), 2))
        ht.insert(pid, p)
        arr.append(p)
    keys = [f"P{random.randint(1, N):05d}" for _ in range(rounds)]
    ht_times, arr_times = [], []

    for k in keys:
        t0 = time.perf_counter_ns()
        _ = ht.search(k)
        t1 = time.perf_counter_ns()
        ht_times.append(t1 - t0)

        t2 = time.perf_counter_ns()
        _ = next((p for p in arr if p.product_id == k), None)
        t3 = time.perf_counter_ns()
        arr_times.append(t3 - t2)

    print("\n📊 Performance Summary (ns):")
    print(f"HashTable - Mean: {int(statistics.mean(ht_times))}, Median: {int(statistics.median(ht_times))}")
    print(f"Array     - Mean: {int(statistics.mean(arr_times))}, Median: {int(statistics.median(arr_times))}")
    print("\nQuick Analysis:")
    print(" - Hash table: O(1) average search time (fast & scalable).")
    print(" - Array: O(n) linear search, slows as dataset grows.")


# Run CLI
if __name__ == "__main__":
    cli_inventory()
