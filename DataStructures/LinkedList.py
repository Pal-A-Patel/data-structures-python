class Node:
    def __init__(self, data):
        self.data = data
        self.next_Node = None

    def __repr__(self):
        return self.data


class LinkedList:
    def __init__(self):
        self.head = None
        self.num_of_node = 0

    def size_of_list(self):
        return self.num_of_node

    def insert_first(self, data):
        self.num_of_node += 1
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next_Node = self.head
            self.head = new_node

    def insert_last(self, data):
        self.num_of_node += 1
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            current_node = self.head
            while current_node.next_Node is not None:
                current_node = current_node.next_Node
            current_node.next_Node = new_node

    def traverse(self):
        current_node = self.head
        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next_Node

    def remove(self,data):
        if self.head is None:
            return
        current_node = self.head
        previous_node = None
        while current_node is not None and current_node.data != data:
            previous_node = current_node
            current_node = current_node.next_Node

        if current_node is None:
            return

        if previous_node is None:
            self.head = current_node.next_Node
        else:
            previous_node.next_Node = current_node.next_Node
            current_node = current_node.next_Node
    """
    Interview type questions
    """
    def middle_node(self):
        fast_pointer = self.head
        slow_pointer = self.head
        while fast_pointer.next_Node and fast_pointer.next_Node.next_Node is not None:
            fast_pointer = fast_pointer.next_Node.next_Node
            slow_pointer = slow_pointer.next_Node
        return slow_pointer.data

    def reverse(self):
        current_pointer = self.head
        previous_node = None
        next_node = None
        while current_pointer is not None:
            next_node = current_pointer.next_node
            current_pointer.next_node = previous_node
            previous_node = current_pointer
            current_pointer = next_node



if __name__ == "__main__":
    linkedlist = LinkedList()
    linkedlist.insert_first(90)
    linkedlist.insert_first(10)
    linkedlist.insert_first(20)
    linkedlist.insert_first(30)
    linkedlist.traverse()