BLACK = 'black'
RED = 'red'

class RedBlackNode:
  def __init__(self, data = None, color = BLACK) -> None:
    self.color = color
    self.data = data
    self.left = None
    self.right = None

  def split(self, node):
    print('need to split')
    
    pass
  
  def insert(self, data):
    print(f'insert data {data}')
    if (self.left == None):
      print(f'no left, add here')
      self.left = RedBlackNode(data, RED)
    elif (self.right == None):
      print(f'no right, add here')
      self.right = RedBlackNode(data, RED)
    elif (self.left.color == RED and self.right.color == BLACK):
      print(f'node full, split')
      return self.split(self)
    else:
      print(f'{self.left.color == RED} {self.right.color == BLACK}')

  def flip_color(self, node):
    if (node.color == RED):
      node.color = BLACK
    elif (node.color == BLACK):
      node.color = RED