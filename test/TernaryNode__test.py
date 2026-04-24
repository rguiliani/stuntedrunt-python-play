import pytest
from ..src.trees.TernaryNode import TernaryNode

def test_ternary_node():
  node = TernaryNode([0, 1])
  assert(node.lower == 0)
  assert(node.upper == 1)

def test_ternary_node_can_get_height():
  node = TernaryNode('data')
  assert(node.get_height() == 1)

def test_ternary_node_contains():
  node = TernaryNode([10, 20])
  assert(node.contains(15))
  assert(not node.contains(5))