import pytest
from ..src.trees.AVLTree import AVLTree

def test_avl_ops():
  tree = AVLTree()
  tree.add(60)
  tree.add(50)
  tree.add(20)
  iterator = tree.get_inorder_iterator()
  for v in iterator:
    print(f'value: {v}')

def test_avl_can_rotate_right():
  tree = AVLTree()
  tree.add(60)
  tree.add(50)
  tree.add(20)
  assert(tree.get_height() == 2)

def test_avl_can_rotate_left():
  tree = AVLTree()
  tree.add(60)
  tree.add(70)
  tree.add(80)
  assert(tree.get_height() == 2)

def test_avl_can_right_left_rotate():
  tree = AVLTree()
  tree.add(60)
  tree.add(50)
  assert(tree.root.left.data == 50)
  assert(tree.get_height() == 2)
  tree.add(20)
  assert(tree.root.left.data == 20)
  assert(tree.root.right.data == 60)
  tree.add(80)
  tree.add(90)
  tree.add(70)
  assert(tree.get_height() == 3)
