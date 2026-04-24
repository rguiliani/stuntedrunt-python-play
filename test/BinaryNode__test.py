import pytest
from ..src.trees.BinaryNode import BinaryNode

def test_binary_node_can_get_height():
  node = BinaryNode('data')
  assert(node.get_height() == 1)

  node.left = BinaryNode('data1')
  assert(node.get_height() == 2)

def test_binary_node_can_get_number_of_nodes():
  node = BinaryNode('data')
  assert(node.get_number_of_nodes() == 1)

  node.left = BinaryNode('data1')
  node.right = BinaryNode('data2')
  assert(node.get_number_of_nodes() == 3)

def test_binary_node_can_check_balance():
  node = BinaryNode('data3')
  assert(node.is_balanced() == True)

  node2 = BinaryNode('data2')
  node.left = node2
  assert(node.is_balanced() == True)

  node3 = BinaryNode('data1')
  node2.left = node3
  assert(node.is_balanced() == False)