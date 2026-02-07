class listnode:
    def __init__(self,val,next=None):
        self.val = val
        self.next = next

class linkedlist:
    def __init__(self):
        self.head = None
        self.size = 0

    def llappend(self, data):
        newnode = listnode(data)

        current = self.head

        if self.head == None:
            self.head = self.newnode
        else:
            while current.next:
                current = current.next
            current.next = self.newnode

        self.size += 1

    def llremove_tail(self):

        current = self.head
        prev = None

        if self.head == None:
            print(f'nothing to remove')
        elif current.next is None:
            self.head = None

            self.size -= 1

        else:
            while current.next:
                prev = current
                current = current.next
            prev.next = None

            self.size -= 1

    def llreverse(self):
        current = self.head
        prev = None

        if current is None:
            print(f"No links to reverse")
        else:
            while current:
                nextnode = current.next
                current.next = prev
                prev = current
                current = nextnode

            self.head = prev


    def llprepend(self,data):

        newnode = listnode(data)

        if self.head is None:
            self.head = newnode
        else:
            newnode.next = self.head
            self.head = newnode

        self.size += 1


    def to_list(self):
        ll = []

        current = self.head
        while current:
            l.append(current.val)
            current = current.next

        return ll


































#
# class listnode:
#     def __init__(self,val):
#         self.val = val
#         self.next = None
#
#
# class linkedlist:
#     def __init__(self):
#         self.head = None
#         self.size = 0
#
#     def llappend(self,data):
#         newnode = listnode(data)
#
#         if self.head is None:
#             self.head = newnode
#
#         else:
#             current = self.head
#             while current.next:
#                 current = current.next
#             current.next = newnode
#
#     def llprepend(self,data):
#         newnode = listnode(data)
#
#         if self.head is None:
#             self.head = newnode
#         else:
#             newnode.next = self.head
#             self.head = newnode
#             self.size += 1
#
#     def to_list(self):
#         """Convert linked list to Python list"""
#         result = []
#
#         current = self.head
#         while current:
#             result.append(current.val)
#             current = current.next
#
#         return result
#
#
#     def revlinklist(self):
#         if self.head is None:
#             print("Linkedlist is empty. Nothing to reverse")
#
#         else:
#             current = self.head
#             prev = None
#
#             while current:
#                 nextnode = current.next
#                 current.next = prev
#                 prev = current
#                 current = nextnode
#
#             self.head = prev


    def display(self):
        if not self.head:
            print("List is empty")
            return

        current = self.head
        while current:
            if current.next:
                print(f"{current.val} --> ", end="")
            else:
                print(f"{current.val} --> None")

            current = current.next  # CRITICAL: Move to next node

def main():

    my_list = linkedlist()

    # Perform append operations
    my_list.llappend(1)
    my_list.llappend(2)
    my_list.llappend(12)
    my_list.display()
    my_list.llprepend(10)
    my_list.display()
    print(f"The linked list is {my_list.to_list()}")

    # my_list.revlinklist()
    #
    # print("Displaying the Revese List")
    # my_list.display()

    print(f"Size: {my_list.size}")


if __name__ == "__main__":
    main()




























