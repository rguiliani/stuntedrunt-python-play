import pytest
from ..src.trees.TwoFourNode import TwoFourNode

def test_two_four_node_can_insert_into_three_node():
  node = TwoFourNode(5)
  node.insert(10)
  node.insert(20)
  