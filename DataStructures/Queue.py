class Queue:
    def __init__(self):
        self.queue = []

    def is_empty(self):
        return self.queue == []

    def enqueue(self, data):
        self.queue.append(data)

    def dequeue(self):
        if self.size_of_queue() < 1:
            return -1
        else:
            data = self.queue[0]
            del self.queue[0]
            return data

    def peek(self):
        return self.queue[0]

    def size_of_queue(self):
        return len(self.queue)

Q = Queue()
Q.enqueue(1)
Q.enqueue(2)
Q.enqueue(3)
print("Popped item: %d" % Q.dequeue())
print("Popped item: %d" % Q.dequeue())
print("Popped item: %d" % Q.dequeue())
print("Popped item: %d" % Q.dequeue())
