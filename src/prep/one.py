from math import factorial

class one:
  def get_matching_sum(self, input, target):
    matches = []
    for x in input:
      match_target = False
      for y in input:
        if sum([x, y]) == target:
          match_target = True
      if (match_target):
        matches.append(x)
    return matches
  def get_number_of_combos(self, n, k):
    return factorial(n) / (factorial(k) * factorial(n - k))
  
  def get_number_of_permutations(self, n, r):
    return factorial(n) / factorial(n - r)

class one_impl_two:
  '''the runtime is: O(n^2) '''
  '''the space required is: inputs * inputs '''
  '''generalize for n-choose-k'''
  def get_matches(self, input, cond):
    matches = []

    for x in input:
      match_target = False
      for y in input:
        if cond(x, y):
          match_target = True
      if (match_target):
        matches.append(x)
    return matches
