import pytest
from ..src.lists.IterableList import IterableList, Iterable

def test_it_can_iterate_a_list():
  list = IterableList()
  list.push('data1')
  list.push('data2')
  assert(list.hasNext() == True)
  assert(list.next() == 'data1')
  assert(list.hasNext() == True)
  assert(list.next() == 'data2')

def test_iterable_interfaces():
  item = Iterable()
  item.next()
  item.hasNext()