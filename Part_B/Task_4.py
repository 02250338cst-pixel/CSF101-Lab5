class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, name):
        self.queue.append(name)

    def dequeue(self):
        if self.is_empty():
            return "No customers"
        return self.queue.pop(0)

    def is_empty(self):
        return len(self.queue) == 0

    def display(self):
        print(self.queue)


# -------- simulation --------
q = Queue()

# adding customers
q.enqueue("Sonam")
q.enqueue("Pema")
q.enqueue("Karma")

print("Customers waiting:")
q.display()

# serving first customer
served = q.dequeue()
print("Serving customer:", served)

print("Remaining queue:")
q.display()