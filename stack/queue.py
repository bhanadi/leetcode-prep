# FIFO
class queue:
    def __init__(self,queuecapacity = 5):
        self.queueinstance = [None] * queuecapacity
        self.front = 0
        self.rear = -1
        self.queuecapacity = queuecapacity
        self.currentsize = 0


    def aqueue(self,item):
        if self.rear == self.queuecapacity - 1:
            print("Queue is full")
        else:
            self.rear += 1
            self.queueinstance[self.rear] = item
            self.currentsize += 1


    def dqueue(self):
        if self.rear == -1:
            print("nothing to remove")
        else:
            itemtoberemoved =self.queueinstance[self.front]
            self.queueinstance[self.front] = None
            self.front += 1
            self.currentsize -= 1
            return itemtoberemoved

    def queuepeek(self):
        if self.rear == -1:
            return None
        else:
            return self.queueinstance[self.front]

    def isqueueempty(self):
        if self.rear == -1:
            return True
        else:
            return False

    def isqueueisfull(self):
        if self.rear == self.queuecapacity - 1:
            return True
        else:
            return False

    def queuesize(self):
        return self.currentsize


def main():
    q = queue()
    q.aqueue(23)
    print(f"Queue after adding the item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")
    q.aqueue(42)
    print(f"Queue after adding the  item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")
    q.aqueue(45)
    print(f"Queue after adding the  item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")
    q.aqueue(46)
    print(f"Queue after adding the  item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")
    q.aqueue(49)
    print(f"Queue after adding the  item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")
    q.aqueue(49)
    print(f"Queue after adding the  item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")

    # q.dqueue()
    # print(f"Queue after deleting the item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")
    # q.dqueue()
    # print(f"Queue after deleting the item: {q.queueinstance[q.front:q.rear + 1]} (size: {q.queuesize()})")




if __name__ == "__main__":
    main()







# Initially thi is an empty queue [None, None, None, None, None]. rear = -1 and front = 0.
# You insert from left and increment rear by 1 each time. When you remove you remove the item that is first in the line from left to right

