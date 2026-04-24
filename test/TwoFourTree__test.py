import pytest
from ..src.trees.TwoFourTree import TwoFourTree
from ..src.trees.TernaryNode import TernaryNode
from ..src.trees.BinaryNode import BinaryNode
from ..src.trees.QuaternaryNode import QuaternaryNode

def test_two_four_tree_can_insert():
  tree = TwoFourTree()
  tree.add(60)
  assert(tree.root.actual.data == 60)
  assert(isinstance(tree.root.actual, BinaryNode))
  tree.add(50)
  assert(isinstance(tree.root.actual, TernaryNode))
  assert(tree.root.actual.lower == 50)
  tree.add(20)
  assert(isinstance(tree.root.actual, QuaternaryNode))
  assert(tree.root.actual.s == 20)
  assert(tree.root.actual.m == 50)
  assert(tree.root.actual.l == 60)
  tree.add(80)
  assert(tree.root.actual.right.actual.upper == 80)
  tree.add(90)
  assert(isinstance(tree.root.actual.right.actual, QuaternaryNode))
  tree.add(70)
  assert(isinstance(tree.root.actual.middle.actual, TernaryNode))
  tree.add(55)
  assert(isinstance(tree.root.actual.middle.actual, QuaternaryNode))
  assert(tree.root.actual.middle.actual.s == 55)
  tree.add(10)
  assert(isinstance(tree.root.actual.left.actual, TernaryNode))
  assert(tree.root.actual.left.actual.lower == 10)
  tree.add(40)
  assert(isinstance(tree.root.actual.left.actual, QuaternaryNode))
  assert(tree.root.actual.left.actual.l == 40)
  tree.add(35)
  assert(isinstance(tree.root.actual, QuaternaryNode))
  assert(tree.root.actual.gs_lm.actual.lower == 35)