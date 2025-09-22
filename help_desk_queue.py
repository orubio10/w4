from node import Node

class Queue:
    """First-In, First-Out queue implemented with singly linked nodes."""
    def __init__(self):
        self.front = None  # head
        self.rear = None   # tail
        self._size = 0

    def enqueue(self, value):
        n = Node(value)
        if not self.front:
            self.front = self.rear = n
        else:
            self.rear.next = n
            self.rear = n
        self._size += 1

    def dequeue(self):
        if not self.front:
            return None
        n = self.front
        self.front = n.next
        if self.front is None:
            self.rear = None
        n.next = None
        self._size -= 1
        return n.value

    def peek(self):
        return None if not self.front else self.front.value

    def print_queue(self):
        if not self.front:
            print("(none)")
            return
        cur = self.front
        while cur:
            print(f"- {cur.value}")
            cur = cur.next

def run_cli():
    q = Queue()
    MENU = """--- Help Desk Ticketing System ---
1. Add customer
2. Help next customer
3. View next customer
4. View all waiting customers
5. Exit
Select an option: """

    while True:
        try:
            choice = input(MENU).strip()
        except EOFError:
            break

        if choice == "1":
            name = input("Enter customer name: ").strip()
            if name:
                q.enqueue(name)
                print(f"{name} added to the queue.\n")
        elif choice == "2":
            val = q.dequeue()
            if val is None:
                print("No customers waiting.\n")
            else:
                print(f"Helped: {val}\n")
        elif choice == "3":
            val = q.peek()
            if val is None:
                print("No customers waiting.\n")
            else:
                print(f"Next customer: {val}\n")
        elif choice == "4":
            print("Waiting customers:")
            q.print_queue()
            print()
        elif choice == "5":
            break
        else:
            print("Please enter 1-5.\n")

if __name__ == "__main__":
    run_cli()
