import pytest
from ..src.trees.TwoThreeTree import TwoThreeTree
from ..src.trees.TernaryNode import TernaryNode
from ..src.trees.BinaryNode import BinaryNode
from uuid import UUID, uuid4

def test_three_tree_create():
  tree = TwoThreeTree()
  tree.add(60)
  assert(tree.get_height() == 1)
  tree.add(50)
  assert(tree.get_height() == 1)
  tree.add(20)
  assert(tree.root.actual.data == 50)
  assert(tree.root.actual.right.actual.data == 60)
  assert(tree.root.actual.left.actual.data == 20)
  tree.add(80)
  assert(tree.root.actual.right.actual.upper == 80)
  tree.add(90)
  assert(isinstance(tree.root.actual, TernaryNode))
  assert(tree.root.actual.left.actual.data == 20)
  assert(tree.root.actual.right.actual.data == 90)
  assert(tree.root.actual.middle.actual.data == 60)
  tree.add(70)
  assert(tree.root.actual.middle.actual.upper == 70)
  tree.add(55)
  assert(tree.root.actual.data == 60)
  assert(tree.root.actual.left.actual.data == 50)
  tree.add(10)
  assert(tree.root.actual.left.actual.left.actual.lower == 10)
  tree.add(40)
  assert(tree.root.actual.left.actual.middle.actual.data == 40)
  tree.add(35)
  assert(tree.root.actual.left.actual.middle.actual.lower == 35)
  assert(tree.get_height() == 3)

def test_ternary_node_can_check_leaf():
  node = TernaryNode()
  assert(node.is_leaf() == True)
  node.right = uuid4()
  assert(node.is_leaf() == False)

# def test_ttt_can_split():
#   tree = TwoThreeTree()
#   id = tree._new_ternary_node([10, 20])
#   tree.root = tree._split(id, 1)
#   assert(isinstance(tree.root, UUID))
#   assert(tree.root.data == 10)

#   id2 = tree._new_ternary_node([10, 20])
#   tree.root = tree._split(id2, 30)
#   assert(tree.root.data == 20)

# def test_ttt_can_add_to_2_node():
#   tree = TwoThreeTree()
#   tree.root = tree.add(BinaryNode(50), 60)
#   assert(tree.root.lower == 50)
#   assert(tree.root.upper == 60)

#   tree = TwoThreeTree()
#   tree.root = tree._add_to_2_node(BinaryNode(50), 40)
#   assert(tree.root.lower == 40)
#   assert(tree.root.upper == 50)

# def test_ttt_add_to_3_node():
#   tree = TwoThreeTree()
#   tree.root = TernaryNode([40, 60])
#   tree.root = tree._add_to_3_node(tree.root, 30)
#   assert(isinstance(tree.root, BinaryNode))
#   assert(tree.root.data == 40)
#   assert(isinstance(tree.root.left, BinaryNode))
#   assert(tree.root.left.data == 30)
#   assert(isinstance(tree.root.right, BinaryNode))
#   assert(tree.root.right.data == 60)
  