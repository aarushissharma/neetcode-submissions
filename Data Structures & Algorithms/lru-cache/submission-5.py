from collections import OrderedDict
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.ordered = OrderedDict()

    def get(self, key: int) -> int:
        if self.capacity < len(self.ordered):
            self.ordered.popitem(last=False)

        if key in self.ordered:
            self.ordered.move_to_end(key)
            return self.ordered[key]
        else:
            return -1

    def put(self, key: int, value: int) -> None:

        self.ordered[key] = value
        self.ordered.move_to_end(key)

        if self.capacity < len(self.ordered):
            # logic to remove val from HM
            self.ordered.popitem(last=False)
        return None