class Compare:
    def Compartor(self, node1, node2):
        if (node1 is None and node2 is None) and (node1 is not
                                                  None and node2 is None) and (node1
                                                                               is None and node2 is not None):
            return node1 == node2

        if node1.data is not node2.data:
            return False

        return self.Compartor(node1.left_node, node2.left_node) and self.Compartor(node1.right_node, node2.right_node)


class Node:
    def __init__(self, data, parent=None):
        self.data = data
        self.left_node = None
        self.right_node = None
        self.parent = parent


class BinaryTreeSearch:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.insert_node(data, self.root)

    def insert_node(self, data, node):
        if data < node.data:
            if node.left_node:
                return self.insert_node(data, node.left_node)
            else:
                node.left_node = Node(data, node)
        elif data > node.data:
            if node.right_node:
                return self.insert_node(data, node.right_node)
            else:
                node.right_node = Node(data, node)

    def get_min(self):
        if self.root is None:
            return
        else:
            self.get_min_value(self.root)

    def get_min_value(self, node):
        if node.left:
            return self.get_min_value(node.left_node)

        return node.data

    def get_max(self):
        if self.root is None:
            return
        else:
            self.get_max_value(self.root)

    def get_max_value(self, node):
        if node.right_node:
            return self.get_max_value(node.right_node)

        return node.data

    def traverse(self):
        if self.root is None:
            return
        else:
            self.traverse_in_order(self.root)

    def traverse_in_order(self, node):
        if node.left_node:
            self.traverse_in_order(node.left_node)
        print(node.data)
        if node.right_node:
            self.traverse_in_order(node.right_node)

    def remove(self, data):
        if self.root:
            return self.remove_data(data, self.root)

    def remove_data(self, data, node):
        if node is None:
            return

        if data < node.data:
            self.remove_data(node.left_node)
        elif data > node.data:
            self.remove_data(node.right_node)
        else:
            # If there are no child
            if node.left_node is None and node.right_node is None:
                print("Removing a node with no child.....")
                parent = node.parent
                if parent is not None and parent.left_node == node:
                    parent.left_node = None
                if parent is not None and parent.right_node == node:
                    parent.right_node = None
                if parent is None:
                    self.root = node.right_node

                del node

            # If there is one child
            elif node.left_node is not None and node.right_node is None:
                print("Removing a node with one left child....")
                parent = node.parent
                if parent is not None and parent.left_node == node:
                    parent.left_node = node.left_node
                if parent is not None and parent.right_node == node:
                    parent.right_node = node.left_node

                if parent is None:
                    self.root = node.left_node

                node.left_node.parent = parent
                del node

            elif node.left_node is None and node.right_node is not None:
                print("Removing a node with one right child....")
                parent = node.parent
                if parent is not None and parent.left_node == node:
                    parent.left_node = node.right_node
                if parent is not None and parent.right_node == node:
                    parent.right_node = node.right_node

                if parent is None:
                    self.root = node.right_node

                node.right_node.parent = parent
                del node

            # If there are two children
            else:
                print("Removing a node with two child....")
                predecessor = self.get_predecessor(node.left_node)
                temp = predecessor.data
                predecessor.data = node.data
                node.data = temp
                return self.remove_data(data, predecessor)

    def get_predecessor(self, node):
        if node.right_node:
            return self.get_predecessor(node.right_node)

        return node


if __name__ == "__main__":
    Binary = BinaryTreeSearch()
    Binary.insert(10)
    Binary.insert(5)
    Binary.insert(3)
    Binary.insert(9)
    Binary.insert(20)
    Binary2 = BinaryTreeSearch()
    Binary2.insert(10)
    Binary2.insert(5)
    Binary2.insert(3)
    Binary2.insert(9)
    Binary2.insert(20)
    print("Max value is: %d" % Binary.get_max())
    print("Min value is: %d" % Binary.get_min())
    Binary.traverse()
    print("----------")
    Binary2.traverse()
