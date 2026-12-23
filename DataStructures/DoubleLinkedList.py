class Node:
    def __init__(self, data):
        self.data = data
        self.next_node = None
        self.previous_node = None

    def __repr__(self):
        return self.data


class DoubleLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insert_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.previous_node = self.tail
            self.tail.next_node = new_node
            self.tail = new_node

    def traverse_forward(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_node


doublelist = DoubleLinkedList()
doublelist.insert_end(1)
doublelist.insert_end(9)
doublelist.insert_end(10)
doublelist.traverse_forward()
