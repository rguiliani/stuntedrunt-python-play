from .Tree import TreeInterface, TreeIteratorInterface
from .BinaryNode import BinaryNode
from .Iterators import PostorderIterator, PreorderIterator, InorderIterator, LevelorderIterator

class BinaryTreeInterface(TreeInterface, TreeIteratorInterface):
  def set_tree(self, data, leftTree, rightTree):
    '''forms a tree whose root node contains a given data object and has as its subtrees the two
given binary trees'''
    pass
  pass

class SearchTreeInterface:
  def get_entry(self, data):
    pass
  def contains(self, data):
    pass

class BinarySearchTree(BinaryTreeInterface, SearchTreeInterface):
  def __init__(self) -> None:
    super().__init__()
    self.root = None
  
  def get_height(self):
    return self.root.get_height()
  
  def get_number_of_nodes(self):
    return self.root.get_number_of_nodes()

  def _find_entry(self, rootNode, data):
    result = None
    if (data == rootNode.data):
      result = rootNode
    elif (data < rootNode.data):
      result = self._find_entry(rootNode.left, data)
    else:
      result = self._find_entry(rootNode.right, data)
    return result

  def get_entry(self, data):
    return self._find_entry(self.root, data)

  def _add_entry(self, rootNode, data):
    assert(rootNode != None)
    if (data < rootNode.data):
      if (rootNode.left):
        self._add_entry(rootNode.left, data)
      else:
        rootNode.left = BinaryNode(data)
    elif (data > rootNode.data):
      if(rootNode.right):
        self._add_entry(rootNode.right, data)
      else:
        rootNode.right = BinaryNode(data)

  def add(self, data):
    if(self.root == None):
      self.root = BinaryNode(data)
    else:
      self._add_entry(self.root, data)

  def search(self, data):
    pass

  def is_empty(self):
    return self.root == None

  def _remove_entry(self, rootNode, data, oldEntry = None):
    if (rootNode):
      rootData = rootNode.data
      if (rootData == data):
        rootNode, oldEntry = self._remove_from_root(rootNode)
      elif (data < rootData):
        (rootNode.left, oldEntry) = self._remove_entry(rootNode.left, data, oldEntry)
      elif (data > rootData):
        (next_root, oldEntry) = self._remove_entry(rootNode.right, data, oldEntry)
        rootNode.right = next_root
      return (rootNode, oldEntry)
    else:
      return (None, None)

  def _remove_largest(self, rootNode):
    print('remove largest')
    if (rootNode.right):
      next_root = self._remove_largest(rootNode.right)
      rootNode.right = next_root
    else:
      rootNode = rootNode.left
    return rootNode

  def _find_largest(self, rootNode):
    '''used to return the largest'''
    if (rootNode.right):
      return self._find_largest(rootNode.right)
    else:
      return rootNode

  def _remove_from_root(self, rootNode):
    '''remove the entry in the root of a given subtree based on how
many children belong to the root'''
    old_entry = None
    if (rootNode.left and rootNode.right):
      largestLeftNode = self._find_largest(rootNode.left)
      old_entry = BinaryNode(rootNode.data)
      rootNode.data = largestLeftNode.data
      rootNode.left = self._remove_largest(rootNode.left)
    elif (rootNode.right):
      old_entry = rootNode
      rootNode = rootNode.right
    elif (rootNode.left):
      old_entry = rootNode
      rootNode = rootNode.left
    else:
      old_entry = rootNode
      rootNode = None
    return (rootNode, old_entry)

  def remove(self, data):
    newRoot, oldEntry = self._remove_entry(self.root, data)
    self.root = newRoot
    return oldEntry

  def get_inorder_iterator(self):
    return InorderIterator(self)

  def get_preorder_iterator(self):
    return PreorderIterator(self)
  
  def get_postorder_iterator(self):
    return PostorderIterator(self)
  
  def get_levelorder_iterator(self):
    return LevelorderIterator(self)