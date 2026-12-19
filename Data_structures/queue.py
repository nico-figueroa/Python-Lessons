from node import Node


class Queue:
  def __init__(self, max_size=None):
    self.head = None
    self.tail = None
    self.max_size = max_size
    self.size = 0
    
  def enqueue(self, value):
    if self.has_space():
      item_to_add = Node(value)
      print("Adding " + str(item_to_add.get_value()) + " to the queue!")
      if self.is_empty():
        self.head = item_to_add
        self.tail = item_to_add
      else:
        if self.tail is not None:
          self.tail.set_next_node(item_to_add)
        self.tail = item_to_add
      self.size += 1
    else:
      print("Sorry, no more room!")
         
  def dequeue(self):
    if self.get_size() > 0:
      item_to_remove = self.head
      assert item_to_remove is not None
      print(str(item_to_remove.get_value()) + " is served!")
      if self.get_size() == 1:
        self.head = None
        self.tail = None
      else:
        assert self.head is not None
        self.head = self.head.get_next_node()
      self.size -= 1
      return item_to_remove.get_value()
    else:
      print("The queue is totally empty!")
  
  def peek(self):
    if self.size > 0:
      assert self.head is not None
      return self.head.get_value()
    else:
      print("No orders waiting!")
  
  def get_size(self):
    return self.size
  
  def has_space(self):
    if self.max_size == None:
      return True
    else:
      return self.max_size > self.get_size()
    
  def is_empty(self):
    return self.size == 0

print("Creating a deli line with up to 10 orders...\n------------")
deli_line = Queue(10) # create a queue with a maximum size of 10
print("Adding orders to our deli line...\n------------")
deli_line.enqueue("egg and cheese on a roll") # 1
deli_line.enqueue("bacon, egg, and cheese on a roll") # 2
deli_line.enqueue("toasted sesame bagel with butter and jelly") # 3
deli_line.enqueue("toasted roll with butter") # 4
deli_line.enqueue("bacon, egg, and cheese on a plain bagel") # 5
deli_line.enqueue("two fried eggs with home fries and ketchup") # 6
deli_line.enqueue("egg and cheese on a roll with jalapeos") # 7
deli_line.enqueue("plain bagel with plain cream cheese") # 8
deli_line.enqueue("blueberry muffin toasted with butter") # 9
deli_line.enqueue("bacon, egg, and cheese on a roll") # 10
# next line tests adding an order when the queue is full
deli_line.enqueue("western omelet with home fries") # 11, should not be added because the queue is full
# the lines below serve all orders in the queue
print("------------\nOur first order will be " + str(deli_line.peek()))
print("------------\nNow serving...\n------------")
deli_line.dequeue() # 1
deli_line.dequeue() # 2
deli_line.dequeue() # 3
deli_line.dequeue() # 4
deli_line.dequeue() # 5
deli_line.dequeue() # 6
deli_line.dequeue() # 7
deli_line.dequeue() # 8
deli_line.dequeue() # 9
deli_line.dequeue() # 10
# next line tests serving an order when the queue is empty
deli_line.dequeue() # 11, should not be served because the queue is empty
# end of tests for serving an order when the queue is empty