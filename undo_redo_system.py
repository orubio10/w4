from node import Node

class Stack:
    """Last-In, First-Out stack implemented with singly linked nodes."""
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, value):
        n = Node(value)
        n.next = self.top
        self.top = n
        self._size += 1

    def pop(self):
        if not self.top:
            return None
        n = self.top
        self.top = n.next
        n.next = None
        self._size -= 1
        return n.value

    def peek(self):
        return None if not self.top else self.top.value

    def print_stack(self):
        if not self.top:
            print("(empty)")
            return
        cur = self.top
        while cur:
            print(f"- {cur.value}")
            cur = cur.next

def run_cli():
    undo_stack = Stack()
    redo_stack = Stack()

    MENU = """--- Undo/Redo Manager ---
1. Perform action
2. Undo
3. Redo
4. View Undo Stack
5. View Redo Stack
6. Exit
Select an option: """

    while True:
        try:
            choice = input(MENU).strip()
        except EOFError:
            break

        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ").strip()
            undo_stack.push(action)
            redo_stack = Stack()  # clear redo history
            print(f"Action performed: {action}\n")
        elif choice == "2":
            val = undo_stack.pop()
            if val is None:
                print("No actions to undo\n")
            else:
                redo_stack.push(val)
                print(f"Undid action: {val}\n")
        elif choice == "3":
            val = redo_stack.pop()
            if val is None:
                print("No actions to redo\n")
            else:
                undo_stack.push(val)
                print(f"Redid action: {val}\n")
        elif choice == "4":
            print("Undo Stack:")
            undo_stack.print_stack()
            print()
        elif choice == "5":
            print("Redo Stack:")
            redo_stack.print_stack()
            print()
        elif choice == "6":
            break
        else:
            print("Please enter 1-6.\n")

if __name__ == "__main__":
    run_cli()
