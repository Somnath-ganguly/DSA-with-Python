# Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Singly Linked List class
class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print("Node inserted at beginning.")

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

        print("Node inserted at end.")

    # Delete from beginning
    def delete_beginning(self):
        if self.head is None:
            print("List is empty.")
        else:
            self.head = self.head.next
            print("Node deleted from beginning.")

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty.")

        elif self.head.next is None:
            self.head = None
            print("Node deleted from end.")

        else:
            temp = self.head

            while temp.next.next:
                temp = temp.next

            temp.next = None
            print("Node deleted from end.")

    # Display linked list
    def display(self):
        if self.head is None:
            print("Linked List is empty.")
        else:
            temp = self.head

            print("Linked List:", end=" ")

            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next

            print("None")


# Main program
sll = SinglyLinkedList()

while True:

    print("\n----- Singly Linked List Menu -----")
    print("1. Insert at Beginning")
    print("2. Insert at End")
    print("3. Delete from Beginning")
    print("4. Delete from End")
    print("5. Display")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        data = int(input("Enter data: "))
        sll.insert_beginning(data)

    elif choice == 2:
        data = int(input("Enter data: "))
        sll.insert_end(data)

    elif choice == 3:
        sll.delete_beginning()

    elif choice == 4:
        sll.delete_end()

    elif choice == 5:
        sll.display()

    elif choice == 6:
        print("Program exited.")
        break

    else:
        print("Invalid choice.")