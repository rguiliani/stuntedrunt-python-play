from uuid import uuid4

class Cache:
    def __init__(self, capacity) -> None:
        self.data = {}
        self.capacity = capacity
        self.usage = []

    def add(self, data):
        if (len(self.usage) == self.capacity):
            self.remove(self.usage.pop(0))
        id = uuid4()
        self.data[id] = data
        self.usage.append(id)
        return id

    def remove(self, id = None):
        if (id):
            try:
                item = self.data[id]
                del self.data[id]
                return item
            except KeyError as e:
                return None
        else:
            del self.data[self.usage[-1]]

    def get(self, id):
        try:
            data = self.data[id]
            if (len(self.usage) == self.capacity):
                if (not id in self.usage):
                    self.remove(self.usage.pop(0))
                    self.usage.append(id)
                else:
                    self.usage.append(self.usage.pop(self.usage.index(id)))
            else:
                self.usage.append(id)
            return data
        except KeyError as e:
            return None

    def clear(self):
        self.data.clear()
        self.usage = []