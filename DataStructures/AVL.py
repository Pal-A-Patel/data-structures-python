class Node:

    def __init__(self, data, parent):
        self.data = data
        self.left_node = None
        self.right_node = None
        self.parent = parent
        self.height = 0


class AVLTree:

    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data, None)
        else:
            self.insert_node(data, self.root)

    def insert_node(self, data, node):
        if data < node.data:
            if node.left_node:
                return self.insert_node(data, node.left_node)
            else:
                node.left_node = Node(data, node)
                node.height = max(self.calc_height(node.left_node), self.calc_height(node.right_node)) + 1
        elif data > node.data:
            if node.right_node:
                return self.insert_node(data, node.right_node)
            else:
                node.right_node = Node(data, node)
                node.height = max(self.calc_height(node.left_node), self.calc_height(node.right_node)) + 1

        self.handle_violation(node)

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
                self.handle_violation(node)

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
                self.handle_violation(node)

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
                self.handle_violation(node)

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

    def calc_height(self, node):
        if node is None:
            return -1
        return node.height

    def balance_parameter(self, node):
        if node is None:
            return 0

        return self.calc_height(node.left_node) - self.calc_height(node.right_node)