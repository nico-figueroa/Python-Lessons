from node import Node

class Stack:
  def __init__(self, limit=1000, item_name=None):
    self.top_item = None
    self.size = 0
    self.limit = limit
    self.item_name = item_name
  
  def push(self, value):
    if self.has_space():
      item = Node(value)
      item.set_next_node(self.top_item)
      self.top_item = item
      self.size += 1
      print("Adding {} to the {}'s stack!".format(value, self.item_name))
    else:
      print("No room for {} in the {}'s stack!".format(value, self.item_name))

  def pop(self):
    if not self.is_empty():
      item_to_remove = self.top_item
      if item_to_remove is not None:
        self.top_item = item_to_remove.get_next_node()
        self.size -= 1
        print("Delivering " + item_to_remove.get_value() + " from the " + str(self.item_name) + "'s stack!")
        return item_to_remove.get_value()
    print("All out of " + str(self.item_name) + "'s stack!")

  def peek(self):
    if not self.is_empty() and self.top_item is not None:
      return self.top_item.get_value()
    print("Nothing to see here!")

  def has_space(self):
    return self.limit > self.size

  def is_empty(self):
    return self.size == 0

  def get_item_name(self):
    return self.item_name

  def set_item_name(self, item_name):
    self.item_name = item_name

  def get_size(self):
    return self.size

  def print_items(self):
    pointer = self.top_item
    print_list = []
    while(pointer):
      print_list.append(pointer.get_value())
      pointer = pointer.get_next_node()
    print_list.reverse()
    print("{0} Stack: {1}".format(self.get_item_name(), print_list))
  
# Defining an empty pizza stack
pizza_stack = Stack(6, "pizza")

# Adding pizzas as they are ready until we have reached the stack limit
pizza_stack.push("pizza #1")
pizza_stack.push("pizza #2")
pizza_stack.push("pizza #3")
pizza_stack.push("pizza #4")
pizza_stack.push("pizza #5")
pizza_stack.push("pizza #6")

# Trying to add another pizza beyond the stack limit
pizza_stack.push("pizza #7")

# Delivering pizzas from the top of the stack down
print("The first pizza to deliver is " + str(pizza_stack.peek()))
pizza_stack.pop()
pizza_stack.pop()
pizza_stack.pop()
pizza_stack.pop()
pizza_stack.pop()
pizza_stack.pop()

# Trying to pop from an empty stack after all pizzas have been delivered:
pizza_stack.pop()