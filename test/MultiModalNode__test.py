import pytest
from ..src.trees.MultiModalNode import MultiModalNode

def test_mmn_can_convert_two_node_to_three_node():
  node = MultiModalNode(0)
  assert(node.actual.data == 0)
  node.insert(2)
  assert(node.actual.upper == 2)

  node = MultiModalNode(50)
  node.insert(60)
  nextRoot = node.insert(20)
  assert(nextRoot.actual.data == 50)

def test_mmn_can_be_created_with_bounds():
  node = MultiModalNode([10, 20])
  assert(node.actual.lower == 10)
  assert(node.actual.upper == 20)

