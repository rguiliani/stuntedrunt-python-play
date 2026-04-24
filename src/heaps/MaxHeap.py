from math import log2
from pprint import pprint

## try one: failed to create a max heap in 45 minutes
## try two: failed to finish the remove max
### completed the insert

class MaxHeapInterface:
  def __init__(self) -> None:
    self.data = []
  def get_max(self):
    pass
  def add(self, data):
    pass
  def reheap(self):
    pass
  def remove_max(self):
    pass

class MaxHeap(MaxHeapInterface):
  def __init__(self) -> None:
    super().__init__()
    self.last_index = 0
  
  def fromList(entries):
    heap = MaxHeap()
    heap.data = [None] + entries
    last_idx = len(entries)
    root_idx = int(last_idx / 2)
    while(root_idx > 0):
      heap.data = heap.reheap(heap.data, root_idx, last_idx)
      root_idx -= 1
    return heap

  '''represents a complete binary tree'''
  def get_level_order_iterator(self):
    pass

  def _has_children(self, id):
    return all(v is not None for v in self.get_children(id))

  def get_children(self, id):
    '''same as the nodes corresponding array index'''
    start = 2 * id
    end = start + 1
    return self.data[start:end]

  def get_parent(self, id):
    parent = int(id / 2)
    if (parent >= 1):
      return parent
    else:
      return 0
    
  def get_max(self):
    if (self.data):
      return self.data[1]
  
  def _get_level_for_data_length(self, length):
    return int(log2(length)) + 1

  def get_level(self):
    if len(self.data) >= 1:
      return self._get_level_for_data_length(len(self.data) - 1)
    else:
      return 1
    
  def _get_next(self, start = 0):
    if self.last_index >= 1:
      pass
    else:
      return 1
    
  def _is_full(self):
    length = len(self.data)
    if (length == 0):
      return True
    elif (length >= 1):
      return self.last_index + 1 >= len(self.data)
    
  def _check_and_add_next_level(self):
    if self._is_full():
      num_add = self.get_level() * 2
      augment = ([None] * num_add)
      self.data = self.data + augment

  def add(self, data):
    self._check_and_add_next_level()
    self.last_index += 1
    next_idx = self.last_index
    parent = self.get_parent(next_idx)
    if (parent != None):
      while (parent > 0 and data > self.data[parent]):
        self.data[self.last_index] = self.data[parent]
        next_idx = parent
        parent = self.get_parent(next_idx)
    self.data[next_idx] = data
    pprint(self.data)

  def reheap(self, heap, root_idx, last_idx):
    done = False
    orphan = heap[root_idx]
    left_child_idx = 2 * root_idx
    while(not done and left_child_idx <= last_idx):
      larger_child_idx = left_child_idx
      right_child_idx = left_child_idx + 1
      if (right_child_idx <= last_idx and
          heap[right_child_idx] > heap[left_child_idx]):
        larger_child_idx = right_child_idx
      if (orphan < heap[larger_child_idx]):
        heap[root_idx] = heap[larger_child_idx]
        root_idx = larger_child_idx
        left_child_idx = 2 * root_idx
      else:
        done = True
    heap[root_idx] = orphan
    return heap

  def _remove_one_and_extra_levels(self):
    self.data[self.last_index] = None
    self.last_index -= 1
    if (self.last_index > 0):
      required_level = self._get_level_for_data_length(self.last_index)
      desired_size = required_level * 2
      current_size = len(self.data)
      diff = current_size - desired_size
      self.data = self.data[0:current_size - diff]
    elif (self.last_index == 0):
      self.data = []

  def remove_max(self):
    root = None
    if (self.last_index != None):
      root = self.data[1]
      self.data[1] = self.data[self.last_index]
      self._remove_one_and_extra_levels()
      if (self.data):
        self.data = self.reheap(self.data, 1, self.last_index)
    pprint(self.data)
    return root