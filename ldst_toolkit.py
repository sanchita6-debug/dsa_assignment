# ===============================
# LINEAR DATA STRUCTURES TOOLKIT
# ===============================

# -------- NODE CLASS --------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


# -------- DYNAMIC ARRAY --------
class DynamicArray:
    def __init__(self):
        self.capacity = 2
        self.size = 0
        self.arr = [0] * self.capacity

    def append(self, value):
        if self.size == self.capacity:
            self.resize()

        self.arr[self.size] = value
        self.size += 1

    def resize(self):
        print(f"Resizing: {self.capacity} -> {self.capacity * 2}")
        self.capacity *= 2
        new_arr = [0] * self.capacity

        for i in range(self.size):
            new_arr[i] = self.arr[i]

        self.arr = new_arr

    def pop(self):
        if self.size == 0:
            print("Array is empty")
            return
        value = self.arr[self.size - 1]
        self.size -= 1
        return value

    def display(self):
        print("Array:", self.arr[:self.size], "| Size:", self.size, "| Capacity:", self.capacity)


# -------- SINGLY LINKED LIST --------
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete(self, value):
        temp = self.head

        if temp and temp.data == value:
            self.head = temp.next
            return

        while temp and temp.next:
            if temp.next.data == value:
                temp.next = temp.next.next
                return
            temp = temp.next

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# -------- DOUBLY LINKED LIST --------
class DoublyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_end(self, value):
        new_node = Node(value)

        if not self.head:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    def insert_after(self, target, value):
        temp = self.head

        while temp:
            if temp.data == target:
                new_node = Node(value)
                new_node.next = temp.next
                new_node.prev = temp

                if temp.next:
                    temp.next.prev = new_node

                temp.next = new_node
                return
            temp = temp.next

    def delete_at_position(self, pos):
        if not self.head:
            return

        temp = self.head

        if pos == 0:
            self.head = temp.next
            if self.head:
                self.head.prev = None
            return

        for _ in range(pos):
            temp = temp.next
            if not temp:
                return

        if temp.prev:
            temp.prev.next = temp.next

        if temp.next:
            temp.next.prev = temp.prev

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")


# -------- STACK --------
class Stack:
    def __init__(self):
        self.head = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        if not self.head:
            print("Stack Empty")
            return
        value = self.head.data
        self.head = self.head.next
        return value

    def peek(self):
        if not self.head:
            return "Stack Empty"
        return self.head.data


# -------- QUEUE --------
class Queue:
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, value):
        new_node = Node(value)

        if not self.tail:
            self.head = self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node

    def dequeue(self):
        if not self.head:
            print("Queue Empty")
            return

        value = self.head.data
        self.head = self.head.next

        if not self.head:
            self.tail = None

        return value

    def front(self):
        if not self.head:
            return "Queue Empty"
        return self.head.data


# -------- PARENTHESES CHECKER --------
def is_balanced(expr):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for char in expr:
        if char in "({[":
            stack.push(char)
        elif char in ")}]":
            if stack.head is None:
                return False
            top = stack.pop()
            if pairs[char] != top:
                return False

    return stack.head is None


# -------- MAIN TEST RUNNER --------
if __name__ == "__main__":

    print("\n--- Dynamic Array ---")
    da = DynamicArray()
    for i in range(10):
        da.append(i)
        da.display()

    print("Pop:", da.pop())
    da.display()

    print("\n--- Singly Linked List ---")
    ll = SinglyLinkedList()
    ll.insert_at_beginning(1)
    ll.insert_at_beginning(2)
    ll.insert_at_end(3)
    ll.traverse()

    ll.delete(2)
    ll.traverse()

    print("\n--- Doubly Linked List ---")
    dll = DoublyLinkedList()
    dll.insert_at_end(1)
    dll.insert_at_end(2)
    dll.insert_at_end(3)
    dll.insert_after(2, 4)
    dll.traverse()

    dll.delete_at_position(1)
    dll.traverse()

    print("\n--- Stack ---")
    s = Stack()
    s.push(10)
    s.push(20)
    print("Pop:", s.pop())
    print("Peek:", s.peek())

    print("\n--- Queue ---")
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    print("Dequeue:", q.dequeue())
    print("Front:", q.front())

    print("\n--- Parentheses Checker ---")
    print("([]):", is_balanced("([])"))
    print("([)]:", is_balanced("([)]"))
    print("(((:", is_balanced("((("))
    print("Empty:", is_balanced(""))