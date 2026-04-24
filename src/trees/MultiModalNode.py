from .TernaryNode import TernaryNode
from .BinaryNode import BinaryNode

def split(rootNode, data):
  lower = rootNode.lower
  upper = rootNode.upper
  if (data < rootNode.lower):
    m = MultiModalNode(lower)
    m.actual.left = MultiModalNode(data)
    m.actual.right = MultiModalNode(upper)
  else:
    m = MultiModalNode(upper)
    m.actual.left = MultiModalNode(lower)
    m.actual.right = MultiModalNode(data)
  print(f'm {m.actual}')
  return m

class MultiModalNode:
  def __init__(self, data) -> None:
    if (type(data) is list):
      self.actual = TernaryNode(data)
    else:
      self.actual = BinaryNode(data)
 
  def insert(self, data):
    if (isinstance(self.actual, TernaryNode)):
      return split(self.actual, data)
    elif (isinstance(self.actual, BinaryNode)):
      bounds = [data, self.actual.data]
      self.actual = TernaryNode([min(bounds), max(bounds)])

  