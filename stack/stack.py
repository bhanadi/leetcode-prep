# LIFO
class stack:
    def __init__(self, stacksize = 10):
        self.stackarray = [None] * stacksize
        self.top = -1
        self.stacksize = stacksize

    def push(self,item):

        if self.top == self.stacksize - 1:
            print("stack is full")
        else:
            self.top += 1
            self.stackarray[self.top] = item


    def pop(self):

        if self.top == - 1:
            print("stack is empty")
        else:
            elementpopped = self.stackarray[self.top]
            self.stackarray[self.top] = None
            self.top -= 1


            return elementpopped


    def stackcurrentsize(self):
        return self.top+1


    def isstackempty(self):
        if self.top == -1:
            print("Yes stack is empty")

        else:
            print("No stack is not empty")


    def stackdisplay(self):

        if self.top == -1:
            print(f"stack is empty")
        else:
            print(f"The stack in its current state is {self.stack_array}")

def main():

        ss = stack()
        ss.stackpush(122)
        ss.stackpush(144)
        ss.stackdisplay()
        ss = stack(3)
        ss.stackpush(4)
        ss.stackdisplay()

        ss.stackpush(4)
        ss.stackdisplay()
        ss.stackpop()
        ss.stackdisplay()
        ss.stackpop()
        ss.isstackempty()


if __name__ == "__main__":
    main()

