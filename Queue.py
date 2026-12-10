class Queue:
    def __init__(self):
        self.queue = []
        self.position = 0
    def enqueue(self, value):
        self.queue.append(value)
        self.position += 1
    def pop(self):
        if self.position == 0:
            raise IndexError('Queue is empty')
        value = self.queue.pop(0)
        self.position -= 1
        return value
    def head(self):
        if self.position == 0:
            raise IndexError('Queue is empty')
        return self.queue[self.position-1]
    def is_empty(self):
        return self.position == 0
    def __str__(self):
        return "".join(str(item) for item in self.queue)
    def __iter__(self):
        while not self.is_empty():
            yield self.dequeue()
