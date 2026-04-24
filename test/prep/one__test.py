'''
Given an array of integers, find two numbers such that
 they add up to a specific target sum. You may assume 
 that each input would have exactly one solution, and you
   may not use the same element twice.

For example, given the array [2, 7, 11, 15] and target 9, the answer would be [2, 7] because 2 + 7 = 9.
'''

'''took 30 minutes to complete'''

import pytest
from pprint import pprint
from ...src.prep.one import one, one_impl_two

def test_get_matching_sum():
  instance = one()
  actual = instance.get_matching_sum([2, 7, 11, 15], 9)
  pprint(actual)
  assert(isinstance(actual, list))
  assert(actual == [2, 7])

def test_get_matching_sum_two():
  instance = one_impl_two()
  actual = instance.get_matches([2, 7, 11, 15], lambda x,y: sum([x, y]) == 9)
  pprint(actual)
  assert(isinstance(actual, list))
  assert(actual == [2, 7])

def test_can_get_combinations():
  instance = one()
  assert(instance.get_number_of_combos(5, 3) == 10)
  assert(instance.get_number_of_combos(10, 1) == 10)
  assert(instance.get_number_of_combos(100, 5) == 75287520)

def test_can_get_permutations():
  instance = one()
  assert(instance.get_number_of_permutations(5, 3) == 60)
  assert(instance.get_number_of_permutations(12, 3) == 1320)
