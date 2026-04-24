import pytest
from ..src.trees.Tree import TreeInterface, TreeIteratorInterface

def test_tree_interface():
  tree = TreeInterface()
  tree.get_root_node()
  tree.get_height()
  tree.is_empty()
  tree.get_number_of_nodes()

def test_tree_iterator_interface():
  tree = TreeIteratorInterface()
  tree.get_preorder_iterator()
  tree.get_postorder_iterator()
  tree.get_inorder_iterator()
  tree.get_levelorder_iterator()