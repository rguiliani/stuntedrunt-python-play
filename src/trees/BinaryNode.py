from ..Node import Node
from .Tree import TreeNodeInterface

class BinaryNode(Node, TreeNodeInterface):
  def __init__(self, data, parent = None) -> None:
    super().__init__(data)
    self.parent = parent
    self.left = None
    self.right = None

  def is_leaf(self):
    return (self.left == None and self.right == None)

  def _get_height(self, node):
    height = 0
    if (node != None):
      left = None
      right = None
      if (isinstance(node, BinaryNode)):
        left = node.left if node.left else None
        right = node.right if node.right else None
      else:
        left = node.actual.left
        right = node.actual.right
      height = 1 + max(self._get_height(left), self._get_height(right))
    return height

  def get_height(self):
    return self._get_height(self)

  def _get_number_of_nodes(self, node):
    left = 0
    right = 0
    if (node.left):
      left = node.left.get_number_of_nodes()
    if (node.right):
      right = node.right.get_number_of_nodes()
    return 1 + left + right

  def get_number_of_nodes(self):
    return self._get_number_of_nodes(self)

  def _get_weight(self, node): 
    lh = node._get_height(self.left)
    rh = node._get_height(self.right)
    return rh - lh

  def get_weight(self):
    return self._get_weight(self)
  
  def is_balanced(self):
    weight = self.get_weight()
    balanced = abs(weight) <= 1
    print(f'balanced: {balanced}')
    return balanced
  
  def __str__(self) -> str:
    return f'>>> {{BinaryNode -- D:{self.data} L:{self.left} R:{self.right}}}'