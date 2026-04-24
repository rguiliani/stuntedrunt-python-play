import pytest
from ..src.lists.DoubleLinkedList import DoubleLinkedList

def test_it_can_do_something():
  list = DoubleLinkedList()
  firstId = list.insert('blah')
  assert(firstId != None)
  secondId = list.insert('blade')
  assert(list.current == secondId)
  thirdId = list.insert('testdata')

  print()
  list.display()

  list.remove(thirdId)
  assert(list.current == secondId)

  print()
  list.display()

def test_it_can_get_root_node():
  list = DoubleLinkedList()
  firstId = list.insert('blah')
  secondId = list.insert('data')
  assert(list.get_root_node() == firstId)
  assert(list.get_by_id(list.get_root_node()).data == "blah")

def test_it_can_remove_the_root():
  list = DoubleLinkedList()
  firstId = list.insert('blah')
  secondId = list.insert('data')
  thirdId = list.insert('third')
  firstItem = list.remove(firstId)
  assert(firstItem != None)
  assert(list.get_root_node() == secondId)
  list.display()

def test_it_can_insert_before():
  list = DoubleLinkedList()
  firstId = list.insert('blah')
  secondId = list.insert('data')
  thirdId = list.insertBefore(secondId, 'third')
  list.display()

  assert(list.get_by_id(thirdId).previous == firstId)

def test_it_can_insert_after():
  list = DoubleLinkedList()
  firstId = list.insert('blah')
  secondId = list.insert('data')
  thirdId = list.insertAfter(firstId, 'third')
  list.display()

  thirdItem = list.get_by_id(thirdId)
  firstItem = list.get_by_id(firstId)
  secondItem = list.get_by_id(secondId)
  assert(thirdItem.previous == firstId)
  assert(thirdItem.next == secondId)
  assert(firstItem.next == thirdId)
  assert(secondItem.next == None)
  assert(secondItem.previous == thirdId)

def test_it_can_insert_before_none():
  list = DoubleLinkedList()
  firstId = list.insert('data1')
  secondId = list.insertBefore(firstId, 'data2')
  firstItem = list.get_by_id(firstId)
  secondItem = list.get_by_id(secondId)
  assert(secondItem.next == firstId)
  assert(firstItem.previous == secondId)
  list.display()

def test_it_can_get_current():
  list = DoubleLinkedList()
  list.insert('test')
  list.display()
  assert(list.get_current() == 'test')

def test_it_can_tell_if_a_list_is_empty():
  list = DoubleLinkedList()
  assert(list.is_empty())
  list.insert('data1')
  assert(not list.is_empty())