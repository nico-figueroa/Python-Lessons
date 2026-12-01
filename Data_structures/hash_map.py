class _DeletedSlot:
    pass

DELETED = _DeletedSlot()

class HashMap:

    def __init__(self, array_size):
        self.array_size = array_size
        self.array: list[list | _DeletedSlot | None] = [None for item in range(array_size)]


    def hash(self, key, count_collisions=0):
        key_bytes = key.encode()
        hash_code = sum(key_bytes)
        return hash_code + count_collisions


    def compressor(self, hash_code):
        return hash_code % self.array_size


    def find_slot(self, key, for_insert=False):

        first_deleted = None

        for number_collisions in range(self.array_size):

            hash_code = self.hash(key, number_collisions)
            array_index = self.compressor(hash_code)
            current_value = self.array[array_index]

            # Completely unused slot
            if current_value is None:
                if for_insert and first_deleted is not None:
                    return first_deleted
                return array_index

            # Previously deleted slot
            if isinstance(current_value, _DeletedSlot):
                if for_insert and first_deleted is None:
                    first_deleted = array_index
                continue

            # Found the requested key
            if current_value[0] == key:
                return array_index

        # We checked the entire array.
        # A deleted location may still be reusable when inserting.
        if for_insert:
            return first_deleted

        return None


    def assign(self, key, value):

        array_index = self.find_slot(key, for_insert=True)

        if array_index is None:
            raise OverflowError("Hash map is full")

        self.array[array_index] = [key, value]


    def retrieve(self, key):

        array_index = self.find_slot(key)

        if array_index is None:
            return None

        current_value = self.array[array_index]

        if current_value is None or isinstance(current_value, _DeletedSlot):
            return None

        return current_value[1]


    def delete(self, key):

        array_index = self.find_slot(key)

        if array_index is None:
            return False

        current_value = self.array[array_index]

        if current_value is None or isinstance(current_value, _DeletedSlot):
            return False

        self.array[array_index] = DELETED

        return True

hash_map = HashMap(15)

hash_map.assign('gabbro', 'igneous')
hash_map.assign('sandstone', 'sedimentary')
hash_map.assign('gneiss', 'metamorphic')

print(hash_map.retrieve('gabbro'))
print(hash_map.retrieve('sandstone'))
print(hash_map.retrieve('gneiss'))

hash_map.delete('sandstone')
print(hash_map.retrieve('sandstone'))