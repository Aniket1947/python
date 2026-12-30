class Stack:
    def __init__(self):
        self.items=[]

    def push(self,value):
        return self.items.append(value)

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def size(self):
        return len(self.items)

    def is_empty(self):
        return len(self.items) == 0
    
    def display(self):
        print(f"Top to bottom: {self.items[::-1]}")


s=Stack()

s.push(10)
s.push(20)
s.push(30)
print(f"After pushing into stack:")
s.display()
print("Popping One element:")
popped=s.pop()
print(f"Popped element {popped}.")
print(f"Top element: {s.peek()}")
s.display()
print(f"Size of current stack is {s.size()}")
print(f"Checked That stcak is emplty or not: {s.is_empty()}")



