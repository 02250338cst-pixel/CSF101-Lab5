class Queue:
    def __init__(self):
        self.queue = []

    # add element to queue
    def enqueue(self, item):
        self.queue.append(item)

    # remove element from queue
    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        return self.queue.pop(0)

    # get front element
    def front(self):
        if self.is_empty():
            return "Queue is empty"
        return self.queue[0]

    # check if empty
    def is_empty(self):
        return len(self.queue) == 0

    # display queue
    def display(self):
        print(self.queue)


# -------- execution --------
q = Queue()

q.enqueue(100)
q.enqueue(200)
q.enqueue(300)

print("Queue after enqueue:")
q.display()

print("Front element:", q.front())

print("Dequeued element:", q.dequeue())

print("Queue after dequeue:")
q.display()