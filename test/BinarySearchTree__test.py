import pytest
from ..src.trees.BinarySearchTree import BinarySearchTree, BinaryNode, InorderIterator, BinaryTreeInterface, SearchTreeInterface

def test_it_can_create_a_BST():
  tree = BinarySearchTree()
  tree.add('data')
  item = tree.search('data')

def test_a_binary_node():
  node1 = BinaryNode('data1')
  node2 = BinaryNode('data2')
  node3 = BinaryNode('data3')

  node1.left = node2
  node2.right = node3

  assert(node1.left.right.data == 'data3')

def test_a_bin_node_is_leaf():
  node = BinaryNode('data')
  assert(node.is_leaf())

def test_a_tree_can_get_root_node():
  tree = BinarySearchTree()
  tree.add('data1')
  print(tree.root)
  assert(tree.root.data == 'data1')

def test_inorder_iterator():
  tree = BinarySearchTree()
  tree.add('data1')
  iterator = InorderIterator(tree)
  assert(iterator.hasNext())
  assert(iterator.next() == 'data1')

def test_bst_can_get_entry():
  tree = BinarySearchTree()
  tree.add('data2')
  tree.add('data1')
  tree.add('data3')

  assert(isinstance(tree.get_entry('data1'), BinaryNode))
  assert(isinstance(tree.get_entry('data2'), BinaryNode))
  assert(isinstance(tree.get_entry('data3'), BinaryNode))

def test_search_tree_interface():
  tree = SearchTreeInterface()
  tree.get_entry('data')
  tree.contains('data')

def test_bst_can_insert_smaller_item_to_left():
  tree = BinarySearchTree()
  tree.add('data2')
  tree.add('data1')
  data2 = tree.get_entry('data2')
  assert(data2.left.data == 'data1')
  tree.add('data3')
  assert(tree.get_entry('data2').right.data == 'data3')

def test_bst_interfaces():
  tree = BinaryTreeInterface()
  left = BinaryTreeInterface()
  right = BinaryTreeInterface()
  tree.set_tree('data1', left, right)

def test_bst_can_add_less_than_left_and_bigger_than_right():
  tree = BinarySearchTree()
  tree.add('data3')
  tree.add('data2')
  tree.add('data1')
  tree.add('data4')
  tree.add('data5')

def test_bst_can_remove_none():
  tree = BinarySearchTree()
  tree.remove('data')

def test_bst_can_remove_root_leaf():
  tree = BinarySearchTree()
  tree.add('data')
  assert(not tree.is_empty())
  item = tree.remove('data')
  assert(tree.is_empty())
  assert(item.data == 'data')

def test_bst_can_remove_right_element():
  tree = BinarySearchTree()
  tree.add('data1')
  tree.add('data2')
  item = tree.remove('data2')
  assert(item.data == 'data2')

  tree.add('data0')
  item2 = tree.remove('data1')
  assert(item2.data == 'data1')

def test_bst_can_remove_left_element():
  tree = BinarySearchTree()
  tree.add('data2')
  tree.add('data1')
  item = tree.remove('data1')
  assert(item.data == 'data1')

  tree.add('data0')
  item2 = tree.remove('data2')
  assert(item2.data == 'data2')

def test_bst_can_find_largest():
  tree = BinarySearchTree()
  tree.add('data1')
  tree.add('data2')

  largest = tree._find_largest(tree.root)
  assert(largest.data == 'data2')

def test_bst_can_remove_largest():
  tree = BinarySearchTree()
  tree.add('data1')
  tree.add('data2')

  next_root = tree._remove_largest(tree.root)
  assert(next_root.data == 'data1')

def test_bst_can_remove_entry():
  tree = BinarySearchTree()
  tree.add('data1')
  tree.add('data2')

  next_root, old_entry = tree._remove_entry(tree.root, 'data2')
  assert(old_entry.data == 'data2')
  assert(next_root.data == 'data1')

def test_bst_can_remove_root_node():
  tree = BinarySearchTree()
  tree.add('data1')
  tree.add('data0')

  next_root, old_entry = tree._remove_from_root(tree.root)
  assert(next_root.data == 'data0')
  assert(old_entry.data == 'data1')

  tree2 = BinarySearchTree()
  tree2.add('data2')
  tree2.add('data3')

  next_root, old_entry = tree._remove_from_root(tree2.root)
  assert(next_root.data == 'data3')
  assert(old_entry.data == 'data2')

  tree3 = BinarySearchTree()
  tree3.add('data1')
  tree3.add('data0')
  tree3.add('data2')

  next_root, old_entry = tree3._remove_from_root(tree3.root)
  assert(next_root.data == 'data0')
  assert(old_entry.data == 'data1')

def test_bst_can_get_preorder_traversal():
  tree = BinarySearchTree()
  tree.add(5)
  tree.add(3)
  tree.add(1)
  iterator = tree.get_preorder_iterator()
  assert(iterator.next() == 5)
  assert(iterator.next() == 3)
  assert(iterator.next() == 1)

def test_bst_can_get_postorder_traversal():
  tree = BinarySearchTree()
  tree.add(5)
  tree.add(3)
  tree.add(1)
  tree.add(2)
  iterator = tree.get_postorder_iterator()
  assert(iterator.next() == 1)
  assert(iterator.next() == 3)
  assert(iterator.next() == 5)

def test_bst_can_get_levelorder_traversal():
  tree = BinarySearchTree()
  tree.add(5)
  tree.add(3)
  tree.add(1)
  tree.add(2)
  iterator = tree.get_levelorder_iterator()
  assert(iterator.next() == 5)
  assert(iterator.next() == 3)
  assert(iterator.next() == 1)
  assert(iterator.next() == 2)

def test_bst_can_get_height():
  tree = BinarySearchTree()
  tree.add(5)
  tree.add(3)
  tree.add(1)
  tree.add(2)
  assert(tree.get_height() == 4)

def test_bst_can_get_number_of_nodes():
  tree = BinarySearchTree()
  tree.add(5)
  tree.add(3)
  tree.add(1)
  tree.add(2)
  assert(tree.get_number_of_nodes() == 4)

