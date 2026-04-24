from ..lists.DoubleLinkedList import DoubleLinkedList
from .Dequeue import Dequeue

class QueueInterface:
  def push(self, data):
    pass

  def pop(self):
    pass

class FIFO(QueueInterface):
  def __init__(self) -> None:
    self.q = Dequeue()

  def push(self, data):
    self.q.addToFront(data)

  def pop(self):
    item = self.q.getBack()
    self.q.removeBack()
    return item

  def getBack(self):
    return self.q.getBack()

class Stack(QueueInterface):
  '''
    adds elements to end, removes end elements first (FILO)
  '''
  def __init__(self) -> None:
    self.q = Dequeue()

  def push(self, data):
    return self.q.addToFront(data)

  def pop(self):
    item = self.q.getFront()
    self.q.removeFront()
    return item
  
  def peak(self):
    return self.q.getFront()

class Priority:
  def add(self, data):
    pass
  def remove(self, data):
    '''removes and returns item with highest priority'''
    pass
  def peek(self):
    '''returns the item with highest priority'''
    pass
  pass