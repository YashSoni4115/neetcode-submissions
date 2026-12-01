class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

class LinkedList:
    
    def __init__(self):
        self.length = -1
        self.head = None
    
    def get(self, index: int) -> int:
        if index > self.length:
            return -1
        
        node = self.head
        for _ in range(index):
            node = node.next
        
        return node.val

    def insertHead(self, val: int) -> None:
        dummy = self.head
        self.head = ListNode(val, next=dummy)
        self.length += 1

    def insertTail(self, val: int) -> None:
        self.length += 1

        if not self.head:
            self.head = ListNode(val, next=None)
            return
        
        tail = self.head
        while tail.next:
            tail = tail.next
        
        tail.next = ListNode(val, next=None)

    def remove(self, index: int) -> bool:
        if index > self.length:
            return False
        
        self.length -= 1

        dummy = None
        node = self.head
        
        for _ in range(index):
            dummy = node
            node = node.next
        
        if not dummy:
            self.head = self.head.next
            return True
        
        dummy.next = node.next
        return True

    def getValues(self) -> List[int]:
        array = []

        node = self.head

        while node:
            array.append(node.val)
            node = node.next

        return array
