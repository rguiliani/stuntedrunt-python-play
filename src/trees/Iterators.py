from ..queues.Queue import Stack, FIFO
from ..lists.Iterable import Iterable

class PreorderIterator(Iterable):
  def __init__(self, tree) -> None:
    self.q = FIFO()
    self.currentNode = tree.root

  def __iter__(self):
    return self

  def hasNext(self):
    return self.currentNode != None

  def next(self):
    nextNode = None
    while (self.currentNode != None):
      self.q.push(self.currentNode)
      self.currentNode = self.currentNode.left
    nextNode = self.q.pop()
    if (nextNode):
      self.currentNode = nextNode.right
      return nextNode.data
    else:
      raise StopIteration

  def __next__(self):
    return self.next()

class InorderIterator(Iterable):
  def __init__(self, tree) -> None:
    self.q = Stack()
    self.currentNode = tree.root

  def __iter__(self):
    return self

  def hasNext(self):
    return self.currentNode != None

  def next(self):
    nextNode = None
    while (self.currentNode != None):
      self.q.push(self.currentNode)
      self.currentNode = self.currentNode.left
    nextNode = self.q.pop()
    if (nextNode):
      self.currentNode = nextNode.right
      return nextNode.data
    else:
      raise StopIteration

  def __next__(self):
    return self.next()

class PostorderIterator(Iterable):
  def __init__(self, tree) -> None:
    self.q = Stack()
    self.currentNode = tree.root

  def __iter__(self):
    return self

  def hasNext(self):
    return self.currentNode != None

  def next(self):
    nextNode = None
    while (self.currentNode != None):
      self.q.push(self.currentNode)
      self.currentNode = self.currentNode.left
    nextNode = self.q.pop()
    print(self.q.peak())
    if (nextNode):
      peeked_item = self.q.peak()
      if (peeked_item and nextNode == peeked_item.left):
        self.currentNode = self.q.peak().right
    return nextNode.data

  def __next__(self):
    return self.next()
  
class LevelorderIterator(Iterable):
  def __init__(self, tree) -> None:
    self.q = FIFO()
    self.currentNode = tree.root
    self.interval = 0
    if (self.currentNode):
      self.q.push(self.currentNode)

  def __iter__(self):
    return self

  def hasNext(self):
    return self.currentNode != None

  def next(self):
    node = self.q.pop()
    if (node.left):
      self.q.push(node.left)
    if (node.right):
      self.q.push(node.right)
    return node.data

  def __next__(self):
    return self.next()
