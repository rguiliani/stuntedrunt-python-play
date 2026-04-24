import pytest
from ..src.lists.SortedList import SortedList

def test_it_can_create_sorted_list():
  list = SortedList(comparator=(lambda x, y: x < y))
  position1 = list.add('data1')
  assert(position1 != None)
  position2 = list.get_position('data1')
  assert(position2 == position1)
  pos3 = list.add('data2')
  assert(pos3 != None)
  assert(list.get_position('data1') == position1)
  list.add('data6')
  list.add('data4')
  list.add('data3')
  list.q.display()