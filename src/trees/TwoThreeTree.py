from .TernaryNode import TernaryNode
from .BinaryNode import BinaryNode
from .MultiModalNode import MultiModalNode
from .Tree import TreeInterface

class TwoThreeTree(TreeInterface):
  def __init__(self) -> None:
    self.root = None

  def get_height(self):
    return self.root.actual.get_height()
  
  def _add_entry(self, rootNode, data):
    print(f'_add entry {rootNode.actual} {data}')
    
    if (isinstance(rootNode.actual, BinaryNode)):
      print(f'adding to 2-node {rootNode.actual.data}')
      if (rootNode.actual.is_leaf()):
        print(f'insert into binary leaf')
        ret = rootNode.insert(data)
      else:
        node = None
        if (data < rootNode.actual.data):
          node = rootNode.actual.left
        elif (data > rootNode.actual.data):
          node = rootNode.actual.right
        ret = self._add_entry(node, data)
        if (ret):
          if (isinstance(ret.actual, BinaryNode)):
            if (ret.actual.data < rootNode.actual.data):
              left = ret.actual.left
              middle = ret.actual.right
              right = rootNode.actual.right
              ret = MultiModalNode([ret.actual.data, rootNode.actual.data])
              ret.actual.left = left
              ret.actual.middle = middle
              ret.actual.right = right
    elif(isinstance(rootNode.actual, TernaryNode)):
      print(f'adding {data} to 3-node [{rootNode.actual.lower}: {rootNode.actual.upper}]')
      if (rootNode.actual.is_leaf()):
        print(f'insert into ternary leaf')
        ret = rootNode.insert(data)
        print(f'produces ret {ret.actual} which should be a binarynode')
      else:
        node = None
        if (data < rootNode.actual.lower):
          node = rootNode.actual.left
        elif (data > rootNode.actual.lower and data < rootNode.actual.upper):
          node = rootNode.actual.middle
        elif (data > rootNode.actual.upper):
          node = rootNode.actual.right
        ret = self._add_entry(node, data)
    return ret

  def add(self, data):
    if (self.root == None):
      self.root = MultiModalNode(data)
    else:
      ret = self._add_entry(self.root, data)
      if (ret):
        if (isinstance(ret.actual, BinaryNode)):
          if (isinstance(self.root.actual, BinaryNode)):
            if (ret.actual.data > self.root.actual.data):
              left = self.root.actual.left
              self.root.insert(ret.actual.data)
              self.root.actual.middle = ret.actual.left
              self.root.actual.right = ret.actual.right
              self.root.actual.left = left
          elif (isinstance(self.root.actual, TernaryNode)):
            ret_left = MultiModalNode(ret.actual.left.actual.data)
            root_lower = MultiModalNode(self.root.actual.lower)
            ret_right = MultiModalNode(ret.actual.right.actual.data)
            root_upper = MultiModalNode(self.root.actual.upper)
            if (not self.root.actual.is_leaf()):
              root_lower.actual.left = self.root.actual.left
              root_lower.actual.right = ret_left
              root_upper.actual.left = ret_right
              root_upper.actual.right = self.root.actual.right
              ret.actual.right = root_upper
              ret.actual.left = root_lower
            self.root = ret
        elif (isinstance(ret.actual, TernaryNode)):
          print('a ternary node was returned')
          if (ret.actual.upper < self.root.actual.data):
            self.root.actual.left = ret
          if (ret.actual.lower > self.root.actual.data):
            self.root.actual.right = ret

