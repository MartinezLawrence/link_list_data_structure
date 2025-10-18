class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def insertatend(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def removebeginning(self):
        if self.head is None:
            return None
        removed_data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return removed_data

    def removeatend(self):
        if self.head is None:
            return None
        if self.head.next is None:
            removed_data = self.head.data
            self.head = None
            self.tail = None
            return removed_data
        current = self.head
        while current.next.next is not None:
            current = current.next
        removed_data = current.next.data
        current.next = None
        self.tail = current
        return removed_data

    def removeat(self, data):
        if self.head is None:
            return None
        if self.head.data == data:
            return self.removebeginning()
        current = self.head
        while current.next is not None:
            if current.next.data == data:
                removed_data = current.next.data
                current.next = current.next.next
                if current.next is None:
                    self.tail = current
                return removed_data
            current = current.next
        return None

    def display(self):
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements
    
    def search(self, word):
        current = self.head
        while current:
            if current.data == word:
                return True
            current = current.next
        return False

    
    

# Test block to check linked list functionality
if __name__ == "__main__":
    ll = LinkedList()
    ll.insertatend('prepare')
    ll.insertatend('sushi')
    ll.insertatend('assemble')
    ll.insertatend('serve')

    print(ll.removebeginning())  # Expect 'prepare'
    print(ll.removeatend())      # Expect 'serve'
    print(ll.removeat('assemble'))       # Expect 'assemble'
    print(ll.removeat('mixing'))       # Expect None
    print(ll.display())          # Expect ['sushi']
    print(ll.search('sushi'))   # Expected True
    print(ll.search('mixing'))  # Expected False

