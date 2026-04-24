from .Tree import TreeNodeInterface

class TernaryNode(TreeNodeInterface):
  def __init__(self, items = []) -> None:
    self.lower = items[0] if len(items) >= 1 else None
    self.upper = items[1] if len(items) >= 2 else None

    self.left = None
    self.middle = None
    self.right = None

  def _get_child_depths(self, node):
    return (
      self._get_height(node.left),
      self._get_height(node.middle),
      self._get_height(node.right)
    )

  def _get_height(self, node):
    height = 0
    if (node):
      height = 1 + max(self._get_child_depths(node))
    return height

  def get_height(self):
    return self._get_height(self)
  
  def is_leaf(self):
    return (self.left == None and
            self.middle == None and
            self.right == None)
  
  def contains(self, data):
    return (data <= self.upper and
            data >= self.lower)

  def __str__(self) -> str:
    return f'>>>{{TernaryNode L:{self.lower} U:{self.upper} L:{self.left} M:{self.middle} R:{self.right} }}'