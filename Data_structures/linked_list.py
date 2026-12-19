from node import Node


# Create your LinkedList class below:
class LinkedList:
  def __init__(self, value=None):
    self.head_node = Node(value)

  def get_head_node(self):
    return self.head_node

  def insert_beginning(self, new_value):
    new_node = Node(new_value)
    new_node.set_next_node(self.head_node)
    self.head_node = new_node
  
  def stringify_list(self):
    string_list = ""
    current_node = self.get_head_node()
    while current_node:
      if current_node.get_value() != None:
        string_list += str(current_node.get_value()) + "\n"
      current_node = current_node.get_next_node()
    return string_list

  def remove_node(self, value_to_remove):
    current_node = self.get_head_node()
    if current_node and current_node.get_value() == value_to_remove:
      self.head_node = current_node.get_next_node()
    else:
      while current_node:
        next_node = current_node.get_next_node()
        if next_node and next_node.get_value() == value_to_remove:
          current_node.set_next_node(next_node.get_next_node())
          current_node = None
        else:
          current_node = next_node

  # Swaps two nodes in the linked list by their values
  def swap_nodes(self, val1, val2):
    print(f'Swapping {val1} with {val2}')

    node1_prev = None
    node2_prev = None
    node1 = self.head_node
    node2 = self.head_node

    if val1 == val2:
      print("Elements are the same — no swap needed")
      return

    while node1 is not None:
      if node1.get_value() == val1:
        break
      node1_prev = node1
      node1 = node1.get_next_node()

    while node2 is not None:
      if node2.get_value() == val2:
        break
      node2_prev = node2
      node2 = node2.get_next_node()

    if (node1 is None or node2 is None):
      print("Swap not possible — one or more elements are not in the list")
      return

    if node1_prev is None:
      self.head_node = node2
    else:
      node1_prev.set_next_node(node2)

    if node2_prev is None:
      self.head_node = node1
    else:
      node2_prev.set_next_node(node1)

    temp = node1.get_next_node()
    node1.set_next_node(node2.get_next_node())
    node2.set_next_node(temp)

  # Returns the nth last node in the linked list
  def nth_last_node(self, n):
    current = None
    tail_seeker = self.head_node
    count = 1
    while tail_seeker:
      tail_seeker = tail_seeker.get_next_node()
      count += 1
      if count >= n + 1:
        if current is None:
          current = self.head_node
        else:
          current = current.get_next_node()
    return current

  # Returns the middle node in the linked list
  def find_middle(self):
    fast = self.head_node
    slow = self.head_node
    while fast:
      fast = fast.get_next_node()
      if fast:
        fast = fast.get_next_node()
        if slow != None:
          slow = slow.get_next_node()
    return slow

# Example usage of the LinkedList class:
# ll = LinkedList(5)
# ll.insert_beginning(70)
# ll.insert_beginning(5675)
# ll.insert_beginning(90)
# print(ll.stringify_list())
# ll.remove_node(90)
# print(ll.stringify_list())

# for i in range(10):
#   ll.insert_beginning(i)

# print(ll.stringify_list())
# ll.swap_nodes(9, 5)
# print(ll.stringify_list())