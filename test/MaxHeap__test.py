import pytest
from ..src.heaps.MaxHeap import MaxHeap, MaxHeapInterface

def test_maxheap_interface():
  heap = MaxHeapInterface()
  heap.get_max()
  heap.add(10)
  heap.reheap()
  heap.remove_max()

def test_maxheap_add():
  heap = MaxHeap()
  heap.add(10)
  assert(heap.get_max() == 10)
  heap.add(11)
  assert(heap.get_max() == 11)
  heap.add(9)
  assert(heap.get_max() == 11)
  heap.add(13)
  assert(heap.get_max() == 13)

def test_maxheap_can_remove_max():
  heap = MaxHeap()
  heap.add(10)
  heap.add(11)
  heap.add(9)
  heap.add(13)
  assert(heap.remove_max() == 13)
  assert(heap.get_max() == 11)
  assert(len(heap.data) == 4)

  heap.add(15)
  heap.add(16)

  heap.remove_max()
  assert(heap.get_max() == 15)
  heap.remove_max()
  assert(heap.get_max() == 11)
  heap.remove_max()
  assert(heap.get_max() == 10)
  heap.remove_max()
  assert(heap.get_max() == 9)
  heap.remove_max()
  assert(heap.get_max() == None)

  heap.add(5)
  assert(heap.get_max() == 5)

def test_max_heap_can_create_from_list():
  heap = MaxHeap.fromList([5, 11, 10, 9])
  print(f'{heap.data}')
  assert(heap.get_max() == 11)
  heap = MaxHeap.fromList([3, 159, 200, 10])
  print(f'{heap.data}')
  assert(heap.get_max() == 200)
