import pytest
from ..src.trees.QuaternaryNode import QuaternaryNode

def test_qnode_has_s_m_l():
  node = QuaternaryNode([-5, 0, 5])
  assert(node.s == -5)
  assert(node.m == 0)
  assert(node.l == 5)

def test_qnode_can_check_leaf_status():
  node = QuaternaryNode([-5, 0, 5])
  node.is_leaf()
  assert(node.is_leaf())

  node.ls = QuaternaryNode([-20, -10, -6])
  assert(not node.is_leaf())