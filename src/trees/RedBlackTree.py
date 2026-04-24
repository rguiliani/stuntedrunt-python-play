from .RedBlackNode import RedBlackNode

class RedBlackTree:
  def __init__(self) -> None:
    self.root = None
    pass

  def add(self, data):
    if (self.root == None):
      print(f'insert into root {data}')
      self.root = RedBlackNode(data)
    else:
      self.root.insert(data)

  def rotate_left(self, node):
    pass