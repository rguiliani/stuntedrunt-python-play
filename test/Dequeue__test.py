import pytest
from ..src.queues.Dequeue import Dequeue

def test_create_dequeue():
  q = Dequeue()
  q.addToFront('data')
  assert(q.getFront() == 'data')
  assert(q.removeFront() == 'data')

  q.addToBack('data2')
  assert(q.getBack() == 'data2')
  q.removeBack()
  assert(q.getBack() == None)

  q.addToBack('data3')
  q.addToBack('data4')
  assert(q.getBack() == 'data4')