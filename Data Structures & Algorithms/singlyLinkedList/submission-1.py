class Node:
    def __init__(self, val: int):
        self.val = val
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def get(self, index: int) -> int:
        curr_node = self.head
        count = 0

        while curr_node is not None:
            if count == index:
                return curr_node.val
            curr_node = curr_node.next
            count += 1
        
        return -1

  

    def insertHead(self, val: int) -> None:
        new_node = Node(val)
        if self.head is None and self.tail is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = self.head
        self.head = new_node


    def insertTail(self, val: int) -> None:
        new_node = Node(val)
        if self.head is None and self.tail is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node
        

    def remove(self, index: int) -> bool:
        if self.head is None:
            return False
        if index == 0:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        curr_node = self.head
        count = 0

        while curr_node is not None and curr_node.next is not None:
            if count == index - 1:
                if curr_node.next == self.tail:
                    self.tail = curr_node
                curr_node.next = curr_node.next.next
                return True
            curr_node = curr_node.next
            count += 1
        
        return False

    def getValues(self) -> List[int]:
        curr_node = self.head
        res = []

        while curr_node is not None:
            res.append(curr_node.val)
            curr_node = curr_node.next

        return res
