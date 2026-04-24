import pytest
from ..src.queues.Queue import FIFO, Priority, QueueInterface, Stack

def test_queue_order():
  q = FIFO()
  q.push("data")
  q.push("otherdata")

  assert(q.pop() == "data")
  assert(q.pop() == "otherdata")

def test_priority_queue_interface():
  q = Priority()
  q.add('data')
  q.remove('data')
  q.peek()

def test_queue_interface():
  q = QueueInterface()
  q.push('data')
  q.pop()

def test_stack_peak():
  q = Stack()
  q.peak()