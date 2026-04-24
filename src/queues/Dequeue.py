from ..lists.DoubleLinkedList import DoubleLinkedList

class Dequeue():
  def __init__(self) -> None:
    super().__init__()
    self.list = DoubleLinkedList()

  def addToFront(self, data):
    return self.list.insert(data)

  def getFront(self):
    if (self.list.current):
      return self.list.get_by_id(self.list.current).data

  def removeFront(self):
    if (self.list.current):
      return self.list.remove(self.list.current)

  def addToBack(self, data):
    if (self.list.tail):
      self.list.insertBefore(self.list.tail, data)
    else:
      self.list.insert(data)

  def getBack(self):
    if(self.list.tail):
      return self.list.get_by_id(self.list.tail).data

  def removeBack(self):
    if (self.list.tail):
      return self.list.remove(self.list.tail)