class DoublyLinkedList():
    def __init__(self, val: int):
        self.val = val
        self.prev_node = None
        self.next_node = None
        

class Deque:
    def __init__(self):
        self.head = None
        self.tail = None
    
    
    def isEmpty(self) -> bool:
        return self.head is None and self.tail is None


    def append(self, value: int) -> None:
        new_node = DoublyLinkedList(value)
        # check if it's first item
        if self.head is None and self.tail is None:
            self.head = new_node
            self.tail = new_node
            return 
        
        self.tail.next_node = new_node
        new_node.prev_node = self.tail
        self.tail = new_node

    def appendleft(self, value: int) -> None:
        new_node = DoublyLinkedList(value)
        # check if it's first item
        if self.head is None and self.tail is None:
            self.head = new_node
            self.tail = new_node
            return

        self.head.prev_node = new_node
        new_node.next_node = self.head
        self.head = new_node


    def pop(self) -> int:
        if self.isEmpty():
            return -1

        # only one item in queue
        if self.head == self.tail:
            val = self.head.val
            self.head = None
            self.tail = None
            return val
        
        val = self.tail.val
        self.tail = self.tail.prev_node
        self.tail.next_node = None
        return val
        



    def popleft(self) -> int:
        if self.isEmpty():
            return -1
        
        # only one item in queue
        if self.head == self.tail:
            val = self.head.val
            self.head = None
            self.tail = None
            return val
        
        val = self.head.val
        self.head = self.head.next_node
        self.head.prev_node = None
        return val


        

