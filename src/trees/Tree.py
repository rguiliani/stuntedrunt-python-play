class TreeInterface:
  def get_root_node(self):
    pass
  def get_height(self):
    pass
  def get_number_of_nodes(self):
    pass
  def is_empty(self):
    pass
  pass

class TreeIteratorInterface: 
  def get_preorder_iterator(self):
    '''root, left, right'''
    pass
  def get_postorder_iterator(self):
    '''left, right, root'''
    pass
  def get_inorder_iterator(self):
    '''left, root, right'''
    pass
  def get_levelorder_iterator(self):
    '''root, left to right, next level'''
    pass

class TreeNodeInterface:
  def is_leaf(self):
    pass