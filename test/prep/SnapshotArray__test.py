'''
Implement a SnapshotArray that supports the following interface:

    SnapshotArray(int length) initializes an array-like data structure with the given length. Initially, each element equals 0.
    void set(index, val) sets the element at the given index to be equal to val.
    int snap() takes a snapshot of the array and returns the snap_id: the total number of times we called snap() minus 1.
    int get(index, snap_id) returns the value at the given index, at the time we took the snapshot with the given snap_id
'''

import pytest
from ...src.prep.SnapshotArray import SnapshotArray

def test_it_can_create_array_with_length():
  instance = SnapshotArray(3)
  instance.set(0, 5)
  snap_id = instance.snap()
  assert(snap_id == 0)
  instance.set(0, 6)
  item = instance.get(0, snap_id)
  assert(item == 5)
  item2 = instance.get(0)
  assert(item2 == 6)