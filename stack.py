"""Stack data structure implementation using arrays"""


class Stack:
    """Stack implementation using Python list as underlying array"""
    
    def __init__(self):
        """Initialize an empty stack"""
        self.items = []
    
    def push(self, item):
        """Add an item to the top of the stack"""
        self.items.append(item)
    
    def pop(self):
        """Remove and return the top item from the stack"""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()
    
    def peek(self):
        """Return the top item without removing it"""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]
    
    def is_empty(self):
        """Check if the stack is empty"""
        return len(self.items) == 0
    
    def size(self):
        """Return the number of items in the stack"""
        return len(self.items)
    
    def __str__(self):
        """String representation of the stack"""
        return f"Stack({self.items})"
    
    def __repr__(self):
        """Developer-friendly representation"""
        return self.__str__()
