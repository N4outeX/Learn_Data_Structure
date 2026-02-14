# BIG O NOTATION
"""
        What is the Big O Notation
    Big O, describe the Time and Space Complexity for the algorithms.
Big O, is a way to express the upper bound of an algoritmh's time or space complexity.
    - Describes the asymoptic behavior (order of growth of time or space in terms of input size)
    - Can be used to compare the efficiency of different algorithms or data structures.
    - It provides an upper limit on the time taken by an algorithm in terms of the size of input. 
We mainly consider the worst case scenario of the algorithm to find its time complexity in terms of Big O

    A Quick way to find Big O of an Expression
    - Ignore the lower order terms and consider only highest order term.
    - Ignore the constant associated with the highest order term.

    Ex: f(n) = 3n³ + 2n² + 4n + 3
    Dominant term: 3n³
    Order of growth: Cubic (n³)
    Big O Notation: O(n³)
"""
# Arrays & Dictionaries
"""
        ARRAYS
    Arrays used many areas in programming. But today I will tell you why used in data structure applications.
Array is a linear data structure that is a collection of data elements of same types. Arrays are stored in
contiguous memory location. It is a static data structure with a fixed size.
Arrays mainly have advantages like random access and cache frienliness over other data structure that make them useful
    
    Below are some applications of array:
    - Storing and accessing data:
    - Searching:
    - Matrices:
    - Implementing other data structure
    - Dynamic programming
    - Data Buffers

"""
arr = []

arr.append("a","b","c","d","e","f") # add a few number in the list

# access the data
print(arr.index("e")) # output is 4
print(arr[3]) # output is "d"

# a kind of search process
print("i" in arr) # False
print("e" in arr) # True

arr.remove("c") # remove 
"""
        DICTIONARIES
    A python dictionary is a data structure that stores data in key-values pairs, where each key is unique and is used to retrieve
its  associated value. It's mainly used when you awnt to store and access data by a name (key) instead of by position like in a list.
"""

student_numbers = {
    "Max":1709,
    "Stacy":2546,
    "Louis":4523,
    "Francis":8914}

print(student_numbers("Louis")) # 4523

#/////////////////////////////////////////////////////////////
"""
        LINKED LISTS
    A linked list is a fundamental data structure in computer science. It mainly allows efficient insertion and deletion operations compared
to arrays. Like arrays, it is also used to implement other data structures like stack, queue and deque.
    A linked list is a type of linear data structure individual items are not necessarily at contiguous locations. The individual items are
called nodes and connected with each other using links.
    
    - A node contains two things firs is data and second is a link that connects it with another node.
    - The first node is called the head node and we can traverse the whole list using this head and next links.

HEAD --> [8 | 2000] --> 27 | 2200] --> [14 | 2400] --> [72 | NULL]
            1800            2000            2200            2400    # These are address (pointers) of the next node

"""

class Node:
    def __init__(self,val):
        self.val = val          # Node
        self.next = None

# val = Value --> Data
# next = The address of the next node

def printLinkedList(head):
    current = head
    while current is not None:          # print the linked lists function
        print(current.val)              # Time Complexity: O(n) | Space Complexity: O(1)
        current = current.next          # Iterative

def printLinkedLists(head):
    if head is None:
        return
    print(head.val)                     # Time Complexity: O(n) | Space Complexity: O(n)
    printLinkedLists(head.next)         # Recursive

def linkedListValue(head):
    current = head
    values = []
    while current is not None:          # function that converts linked list to array
        values.append(current.val)      # Time Complexity: O(n) | Space Complexity: O(n)
        current = current.next          # Iterative
    return values

def linkedListValues(head):
    values = []
    def fillValues(head,values):        # Time Complexity: O(n) | Space Complexity: O(n)
        if head is None:                # Recursive
            return                      # why was a nested function used ?
        values.append(head.val)         # Because if recursive function creates new list a every call, the values are lost
        fillValues(head.next)           # That's why we create the list externally and then we send is a parameter to recursive function 
    fillValues(head)
    return values

#/////////////////////////////////////////////////////////////
"""
        STACK & QUEUE
    Stack is a linear data structure that follows LiFo (Last in first out) Principle, the last element inserted is the fist to be popped out.
It means both insertion and deletion operations happen at one and only. For ex: Stack of Plates: The last plate placed on top is the first one you pick up.
    - New elements are always pushed on top.
    - Removal (pop) also happens only from the top.
    - This ensure a strict order: Last in --> First out.

    Queue is a linear data structure that follows FiFo (First in First out) Principle, so the first element inserted is the first to be popped out.
For ex: The bread tail. The person comes to buy bread, if in the first line takes the bread and out. So first in first out.
The difference between stack and queue is in removing element. In a stack we remove the last elements added, while in a queue we remove
the first elements added.
""" 

# Simple stack implementation
stack = []
print("Stack:")
print(stack)

stack.append("a")
stack.append("b")
stack.append("c")
stack.append("d")

print("\n   Elements popped from stack")
print(stack.pop())
print(stack.pop())
print(stack.pop())
print(stack.pop())

print("\n After stack elements are popped:")
print(stack)

# Simple queue implementation
queue = []
queue.append("a")
queue.append("b")
queue.append("c")
queue.append("d")

print("Initial queue:",queue)

print("Elements dequeued from queue:")
print(queue.pop(0))
print(queue.pop(0))
print(queue.pop(0))
print(queue.pop(0))

print("Queue after removing elements:",queue)

#/////////////////////////////////////////////////////////////