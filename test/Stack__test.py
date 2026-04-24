import pytest
from ..src.queues.Queue import Stack

def test_it_can_create_stack():
  stack = Stack()
  stack.push('test')
  stack.push('testtwo')
  item1 = stack.pop()
  assert(item1 == "testtwo")
  item2 = stack.pop()
  assert(item2 == "test")