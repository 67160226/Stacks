class Stack :
    def __init__(self):
        self.list = []
    
    def push(self,item):
        self.list.append(item)
    
    def pop(self):
        if self.is_empty():
            return "Stack is empty!"
        else:
            return self.list.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty!"
        else:
            return self.list[-1]
            
    def is_empty(self):
        return len(self.list) == 0
        
    def size(self):
        return len(self.list) 
        
item = Stack()

print("Is empty?", item.is_empty())

for i in range(1,6):
    item.push(i)

print("Size after push:", item.size())
print("Top element:", item.peek())

print("Pop:", item.pop())
print("Pop:", item.pop())
print("Pop:", item.pop())
print("Pop:", item.pop())
print("Pop:", item.pop())

print("Is empty?", item.is_empty())
print("Pop from empty:", item.pop())
