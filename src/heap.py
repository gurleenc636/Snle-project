class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, item):
        self.heap.append(item)
        self.heap.sort(key=lambda x: x[0])

    def pop(self):
        if self.heap:
            return self.heap.pop(0)
        return None

    def is_empty(self):
        return len(self.heap) == 0


class MaxHeap:
    def __init__(self):
        self.heap = []

    def push(self, package):
        self.heap.append(package)
 
        self.heap.sort(key=lambda x: -x[1])

    def pop(self):
        if self.heap:
            return self.heap.pop(0)
        return None

    def peek(self):
        if self.heap:
            return self.heap[0]
        return None

    def is_empty(self):
        return len(self.heap) == 0