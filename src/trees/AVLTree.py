from .BinarySearchTree import BinarySearchTree

class AVLTree(BinarySearchTree):
  '''
  a binary search tree that rearranges nodes when unbalanced
  '''
  def __init__(self) -> None:
    super().__init__()

  def _rebalance(self, node):
    nextRoot = node
    if (node.is_balanced() == False):
      weight = node.get_weight()
      if (weight > 0):
        nextRoot = self._rotate_left(node)
        nextRootWeight = nextRoot.get_weight()
        if (nextRootWeight > 1):
          nextRoot = self._rotate_left_right(node)
      elif (weight < 0):
        nextRoot = self._rotate_right(node)
        nextRootWeight = nextRoot.get_weight()
        if (nextRootWeight > 1):
          nextRoot = self._rotate_right_left(node)
    return nextRoot

  def add(self, data):
    super().add(data)
    self.root = self._rebalance(self.root)

  def remove(self, data):
    super().remove(data)
    self.root = self._rebalance(self.root)

  def _rotate_right(self, root_node):
    node_c = root_node.left
    root_node.left = node_c.right
    node_c.right = root_node
    return node_c

  def _rotate_left(self, root_node):
    node_c = root_node.right
    root_node.right = node_c.left
    node_c.left = root_node
    return node_c

  def _rotate_right_left(self, root_node):
    node_c = root_node.right
    root_node.right = self._rotate_right(node_c)
    return self._rotate_left(root_node)
  
  def _rotate_left_right(self, root_node):
    node_c = root_node.left
    root_node.left = self._rotate_left(node_c)
    return self._rotate_right(root_node)
