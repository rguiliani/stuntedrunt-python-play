import pytest
from ..src.LRUCache import Cache

def test_can_drop_least_recently_used():
  cache = Cache(3)
  id = cache.add(5)
  id2 = cache.add(10)
  id3 = cache.add(15)
  id4 = cache.add(20)
  assert(cache.get(id2) == 10)
  assert(cache.get(id3) == 15)
  assert(cache.get(id4) == 20)