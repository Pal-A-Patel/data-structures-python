class Stack:
    def __init__(self):
        self.stack = []
        self.max_stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if self.stack_size() < 1:
            return -1
        data = self.stack[-1]
        del self.stack[-1]
        return data

    def peek(self):
        return self.stack[-1]

    def is_empty(self):
        return self.stack == []

    def stack_size(self):
        return len(self.stack)

Stack = Stack()
Stack.push(1)
Stack.push(2)
Stack.push(3)
Stack.push(4)
print("Size of the stack: %d" % Stack.stack_size())
print("Popped Item: %d" % Stack.pop())
print("Size of the stack: %d" % Stack.stack_size())
print("Peeked Item: %d" % Stack.peek())
print("Size of the stack: %d" % Stack.stack_size())
print("Popped Item: %d" % Stack.pop())
print("Popped Item: %d" % Stack.pop())
print("Popped Item: %d" % Stack.pop())
print("Popped Item: %d" % Stack.pop())

