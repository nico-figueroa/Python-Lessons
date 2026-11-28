from Data_structures.node import Node

class DoublyLinkedList:
  def __init__(self):
    self.head_node = None
    self.tail_node = None
  
  def add_to_head(self, new_value):
    new_head = Node(new_value)
    current_head = self.head_node

    if current_head != None:
      current_head.set_prev_node(new_head)
      new_head.set_next_node(current_head)

    self.head_node = new_head

    if self.tail_node == None:
      self.tail_node = new_head

  def add_to_tail(self, new_value):
    new_tail = Node(new_value)
    current_tail = self.tail_node

    if current_tail != None:
      current_tail.set_next_node(new_tail)
      new_tail.set_prev_node(current_tail)

    self.tail_node = new_tail

    if self.head_node == None:
      self.head_node = new_tail

  def remove_head(self):
    removed_head = self.head_node

    if removed_head == None:
      return None

    self.head_node = removed_head.get_next_node()

    if self.head_node != None:
      self.head_node.set_prev_node(None)

    if removed_head == self.tail_node:
      self.remove_tail()

    return removed_head.get_value()

  def remove_tail(self):
    removed_tail = self.tail_node

    if removed_tail == None:
      return None

    self.tail_node = removed_tail.get_prev_node()

    if self.tail_node != None:
      self.tail_node.set_next_node(None)

    if removed_tail == self.head_node:
      self.remove_head()

    return removed_tail.get_value()

  def remove_by_value(self, value_to_remove):
    node_to_remove = None
    current_node = self.head_node

    while current_node != None:
      if current_node.get_value() == value_to_remove:
        node_to_remove = current_node
        break

      current_node = current_node.get_next_node()

    if node_to_remove == None:
      return None

    if node_to_remove == self.head_node:
      self.remove_head()
    elif node_to_remove == self.tail_node:
      self.remove_tail()
    else:
      next_node = node_to_remove.get_next_node()
      prev_node = node_to_remove.get_prev_node()
      if next_node is not None:
        next_node.set_prev_node(prev_node)
      if prev_node is not None:
        prev_node.set_next_node(next_node)

    return node_to_remove

  def stringify_list(self):
    string_list = ""
    current_node = self.head_node
    while current_node:
      if current_node.get_value() != None:
        string_list += str(current_node.get_value()) + "\n"
      current_node = current_node.get_next_node()
    return string_list

# Subway line Example:

subway = DoublyLinkedList()
subway.add_to_head("Times Square")
subway.add_to_head("Grand Central")
subway.add_to_head("Central Park")

print(subway.stringify_list())

subway.add_to_tail("Penn Station")
subway.add_to_tail("Wall Street")
subway.add_to_tail("Brooklyn Bridge")

print(subway.stringify_list())

subway.remove_head()
subway.remove_tail()

print(subway.stringify_list())

subway.remove_by_value("Times Square")

print(subway.stringify_list())

# Create a new doubly linked list
my_list = DoublyLinkedList()

# Add nodes to both ends of the list
my_list.add_to_head("B")
my_list.add_to_head("A")
my_list.add_to_tail("C")
my_list.add_to_tail("D")
my_list.add_to_tail("E")

print("Original list:")
print(my_list.stringify_list())


# Remove the head
removed_head = my_list.remove_head()

print("Removed head:", removed_head)
print("List after removing head:")
print(my_list.stringify_list())


# Remove the tail
removed_tail = my_list.remove_tail()

print("Removed tail:", removed_tail)
print("List after removing tail:")
print(my_list.stringify_list())


# Remove a specific value from the middle
removed_node = my_list.remove_by_value("C")

if removed_node is not None:
    print("Removed from middle:", removed_node.get_value())
else:
    print("Node not found in the middle.")
if removed_node is not None:
    print("Removed from middle:", removed_node.get_value())
print("List after removing C:")
print(my_list.stringify_list())


# Traverse backward from the tail
print("List traversed backward:")

current_node = my_list.tail_node

while current_node != None:
    print(current_node.get_value())
    current_node = current_node.get_prev_node()