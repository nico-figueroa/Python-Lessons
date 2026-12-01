from linked_list import LinkedList
from blossom_lib import flower_definitions 

class HashMap:
  def __init__(self, size):
    self.array_size = size
    self.array = [LinkedList() for item in range(self.array_size)]

  def hash(self, key):
    return sum(key.encode())
  
  def compress(self, hash_code):
    return hash_code % self.array_size

  def assign(self, key, value):
    array_index = self.compress(self.hash(key))
    list_at_array = self.array[array_index]
    current = list_at_array.get_head_node()
    while current is not None:
      item = current.get_value()
      if item is not None and item[0] == key:
        item[1] = value
        return
      current = current.get_next_node()

    list_at_array.insert_beginning([key, value])
  
  def retrieve(self, key):
    array_index = self.compress(self.hash(key))
    list_at_index = self.array[array_index]

    current = list_at_index.get_head_node()
    while current is not None:
      item = current.get_value()
      if item is not None and item[0] == key:
        return item[1]
      current = current.get_next_node()
    
    return None

blossom = HashMap(len(flower_definitions))
for element in flower_definitions:
  blossom.assign(element[0], element[1])

print(blossom.retrieve('daisy'))
print(blossom.retrieve('begonia'))
print(blossom.retrieve('magnolia'))
print(blossom.retrieve('rose'))