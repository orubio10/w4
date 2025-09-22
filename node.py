class Node:
    """Simple singly linked list node used by Stack and Queue."""
    __slots__ = ("value", "next")
    def __init__(self, value):
        self.value = value
        self.next = None

    def __repr__(self):
        return f"Node({self.value!r})"
