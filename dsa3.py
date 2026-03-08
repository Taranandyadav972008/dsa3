

#Q1


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def pop(self):
        # Case 1: empty list
        if not self.head:
            return None

        # Case 2: only one node
        if not self.head.next:
            value = self.head.data
            del self.head
            self.head = None
            return value

        # Case 3: more than one node
        current = self.head
        while current.next.next:  # stop at second-to-last node
            current = current.next
        value = current.next.data
        del current.next
        current.next = None
        return value

    def __repr__(self):
        nodes = []
        current = self.head
        while current:
            nodes.append(str(current.data))
            current = current.next
        return f"<SinglyLinkedList: [{', '.join(nodes)}]>"


#Q2

class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next
    
    def __repr__(self):
        return f'<ListNode: {self.data}>'

class SinglyLinkedList():
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<SinglyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def append(self, value):
        """
        Append a value to the end of the list
        """
        new_node = ListNode(value)
        if not self._tail:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def pop(self):
        """
        Remove and return the last element of the list.
        Returns None if the list is empty.
        """
        # Case 1: empty list
        if not self._head:
            return None

        # Case 2: list has only one node
        if self._head == self._tail:
            value = self._head.data
            del self._head
            self._head = self._tail = None
            self._size = 0
            return value

        # Case 3: list has more than one node
        current = self._head
        while current.next != self._tail:  # stop at second-to-last node
            current = current.next

        value = self._tail.data
        del self._tail
        self._tail = current
        self._tail.next = None
        self._size -= 1
        return value


#Q3


class ListNode():
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next
    
    def __repr__(self):
        return f'<ListNode: {self.data}>'

class SinglyLinkedList():
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<SinglyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def append(self, value):
        """
        Append a value to the end of the list
        """
        new_node = ListNode(value)
        if not self._tail:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def pop(self):
        """
        Remove and return the last element of the list.
        Returns None if the list is empty.
        """
        # Case 1: empty list
        if not self._head:
            return None

        # Case 2: list has only one node
        if self._head == self._tail:
            value = self._head.data
            del self._head
            self._head = self._tail = None
            self._size = 0
            return value

        # Case 3: list has more than one node
        current = self._head
        while current.next != self._tail:  # stop at second-to-last node
            current = current.next

        value = self._tail.data
        del self._tail
        self._tail = current
        self._tail.next = None
        self._size -= 1
        return value


#Q3

def remove(self, index):


    # Check index bounds
    if index < 0 or index >= self._size:
        raise ValueError("Index out of bounds")

    previous_node = None
    current_node = self._head

    # Traverse to the node at the given index
    for _ in range(index):
        previous_node = current_node
        current_node = current_node.next

    # Save value to return
    value = current_node.data

    # Remove node
    if previous_node is None:
        # Removing head
        self._head = current_node.next
        if self._head is None:
            # List is now empty, update tail
            self._tail = None
    else:
        # Removing middle or tail
        previous_node.next = current_node.next
        if current_node == self._tail:
            self._tail = previous_node

    # Delete node and update size
    del current_node
    self._size -= 1

    return value



#Q4

class ListNode:
    def __init__(self, data=None, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

    def __repr__(self):
        return f'<ListNode: {self.data}>'

    def __str__(self):
        return str(self.data)


class DoublyLinkedList:
    def __init__(self):
        self._head = self._tail = None
        self._size = 0

    def __repr__(self):
        current_node = self._head
        values = ''
        while current_node:
            values += f', {current_node.data}'
            current_node = current_node.next
        plural = '' if self._size == 1 else 's'
        return f'<DoublyLinkedList ({self._size} element{plural}): [{values.lstrip(", ")}]>'

    def __len__(self):
        return self._size

    def __iter__(self):
        self._iter_index = self._head
        return self

    def __next__(self):
        if self._iter_index:
            value = self._iter_index.data
            self._iter_index = self._iter_index.next
            return value
        else:
            raise StopIteration

    def __getitem__(self, index):
        if index < 0 or index >= self._size:
            raise ValueError('Index out of bounds')
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next
        return current_node.data

    def __setitem__(self, index, value):
        if index < 0 or index >= self._size:
            raise ValueError('Index out of bounds')
        current_node = self._head
        for _ in range(index):
            current_node = current_node.next
        current_node.data = value

    def append(self, value):
        new_node = ListNode(value, prev=self._tail)
        if self._head is None:
            self._head = self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def pop(self):
        if self._size == 0:
            return None

        node_to_remove = self._tail
        value = node_to_remove.data

        if self._head == self._tail:
            # Only one node in list
            self._head = self._tail = None
        else:
            self._tail = node_to_remove.prev
            self._tail.next = None

        del node_to_remove
        self._size -= 1
        return value

    def contains(self, value):
        for node_value in self:
            if value == node_value:
                return True
        return False

    def clear(self):
        current_node = self._head
        while current_node:
            nxt = current_node.next
            del current_node
            current_node = nxt
        self._head = self._tail = None
        self._size = 0

    def insert(self, index, value):
        """
        Insert a new node with value at the position given by index.
        """
        if index < 0 or index > self._size:
            raise ValueError("Index out of bounds")

        new_node = ListNode(value)

        if index == 0:
            # Insert at head
            new_node.next = self._head
            if self._head:
                self._head.prev = new_node
            self._head = new_node
            if self._tail is None:
                # List was empty
                self._tail = new_node
        elif index == self._size:
            # Insert at tail (like append)
            new_node.prev = self._tail
            if self._tail:
                self._tail.next = new_node
            self._tail = new_node
            if self._head is None:
                self._head = new_node
        else:
            # Insert in the middle
            current_node = self._head
            for _ in range(index):
                current_node = current_node.next
            previous_node = current_node.prev

            new_node.prev = previous_node
            new_node.next = current_node
            previous_node.next = new_node
            current_node.prev = new_node

        self._size += 1



#Q5


def remove(self, index):
    """
    Remove a node from the list at the given index.

    Parameters:
    - index: The position of the node to remove.

    Returns:
    - The value of the removed node.

    Raises:
    - ValueError: if index is out of bounds.
    """
    if index < 0 or index >= self._size:
        raise ValueError("Index out of bounds")

    if self._size == 0:
        return None  # List is empty

    # Removing head
    if index == 0:
        node_to_remove = self._head
        value = node_to_remove.data
        self._head = node_to_remove.next
        if self._head:
            self._head.prev = None
        else:
            # List became empty
            self._tail = None
        del node_to_remove
        self._size -= 1
        return value

    # Removing tail
    if index == self._size - 1:
        node_to_remove = self._tail
        value = node_to_remove.data
        self._tail = node_to_remove.prev
        if self._tail:
            self._tail.next = None
        else:
            # List became empty
            self._head = None
        del node_to_remove
        self._size -= 1
        return value

    # Removing from middle
    current_node = self._head
    for _ in range(index):
        current_node = current_node.next

    value = current_node.data
    previous_node = current_node.prev
    next_node = current_node.next

    previous_node.next = next_node
    next_node.prev = previous_node

    del current_node
    self._size -= 1

    return value





