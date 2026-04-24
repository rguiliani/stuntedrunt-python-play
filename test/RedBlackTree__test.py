import pytest
from ..src.trees.RedBlackTree import RedBlackTree
from ..src.trees.RedBlackNode import RedBlackNode, RED, BLACK

def test_rbtree_can_create():
  tree = RedBlackTree()
  tree.add(60)
  assert(isinstance(tree.root, RedBlackNode))
  assert(tree.root.color == BLACK)
  assert(tree.root.data == 60)
  tree.add(50)
  assert(isinstance(tree.root.left, RedBlackNode))
  assert(tree.root.left.data == 50)
  assert(tree.root.left.color == RED)
  tree.add(20)
  assert(isinstance(tree.root.right, RedBlackNode))
  assert(tree.root.right.data == 20)
  tree.add(80)
  assert(isinstance(tree.root.right.left, RedBlackNode))
  tree.add(90)
  tree.add(70)
  tree.add(55)
  tree.add(10)
  tree.add(40)
  tree.add(35)