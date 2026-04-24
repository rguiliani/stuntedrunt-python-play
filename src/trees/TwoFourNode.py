from .BinaryNode import BinaryNode
from .TernaryNode import TernaryNode
from .QuaternaryNode import QuaternaryNode

def split_quat(node):
  m = TwoFourNode(node.m)
  s = TwoFourNode(node.s)
  l = TwoFourNode(node.l)
  m.actual.left = s
  m.actual.right = l
  return m.actual

class TwoFourNode:
  def __init__(self, data = None) -> None:
    if (type(data) is list):
      if (len(data) <= 2):
        self.actual = TernaryNode(data)
      else:
        self.actual = QuaternaryNode(data)
    else:
      if (data):
        self.actual = BinaryNode(data)
      else:
        self.actual = None

  def insert(self, data):
    if (isinstance(self.actual, BinaryNode)):
      print(f'insert into bin node {self.actual}')
      if (self.actual.is_leaf()):
        print(f'bin node, can insert to be a ternary node')
        bounds = [data, self.actual.data]
        self.actual = TernaryNode([min(bounds), max(bounds)])
      else:
        print(f'RECURSE:: insert into non-leaf bin node')
        node = self.actual.left if data < self.actual.data else self.actual.right if data > self.actual.data else None
        ret = node.insert(data)
        if (ret):
          print(f'subinsert ret {ret}')
          print(f'subinsert root {self.actual}')
          print(f'set self.actual = a new ternary node')
          bounds = [ret.data, self.actual.data]
          print(f'{min(bounds), max(bounds)}')
          node = TernaryNode([min(bounds), max(bounds)])
          node.right = ret.right
          node.middle = ret.left
          node.left = self.actual.left
          self.actual = node
          print('need to insert into children')
          self.insert(data)
    elif (isinstance(self.actual, TernaryNode)):
      if (self.actual.is_leaf()):
        print(f'tern node is leaf')
        print(f'ternary node can insert to quaternary node')
        if (data < self.actual.lower):
          self.actual = QuaternaryNode([data, self.actual.lower, self.actual.upper])
        elif (data > self.actual.lower and data < self.actual.upper):
          self.actual = QuaternaryNode([self.actual.lower, data, self.actual.upper])
        elif (data > self.actual.upper):
          self.actual = QuaternaryNode([self.actual.lower, self.actual.upper, data])
      else:
        print(f'tern node is not leaf')
        node = None
        if (data < self.actual.lower):
          print(f'inserting left')
          node = self.actual.left
          ret = node.insert(data)
          if (ret):
            print(f'tern node insert returned bin node, a quat node split, merge')
            print(f'tern -> quat: bin {ret}')
            bounds = [ret.data, self.actual.lower, self.actual.upper]
            s = min(bounds)
            l = max(bounds)
            m_bound = bounds
            for x in set(m_bound).intersection([s, l]):
              m_bound.remove(x)
            print(f'middle {m_bound[0]}')
            node = QuaternaryNode([s, m_bound[0], l])
            print(f'new root without children yet: {node}')
            node.ls = ret.left
            node.gs_lm = ret.right
            node.gm_ll = self.actual.middle
            node.gl = self.actual.right
            self.actual = node
            self.insert(data)
        elif (data > self.actual.lower and data < self.actual.upper):
          print(f'inserting middle')
          node = self.actual.middle
          ret = node.insert(data)
          if (ret):
            print(f'tern node insert returned bin node, a quat node split, merge')
            print(f'tern -> quat: bin {ret}')
            bounds = [ret.data, self.actual.lower, self.actual.upper]
            s = min(bounds)
            l = max(bounds)
            m_bound = bounds
            for x in set(m_bound).intersection([s, l]):
              m_bound.remove(x)
            print(f'middle {m_bound[0]}')
            node = QuaternaryNode([s, m_bound[0], l])
            print(f'new root without children yet: {node}')
            node.ls = self.actual.left
            node.gs_lm = ret.left
            node.gm_ll = ret.right
            node.gl = self.actual.right
            self.actual = node
            self.insert(data)
        elif (data > self.actual.upper):
          print(f'inserting right')
          node = self.actual.right
          ret = node.insert(data)
          if (ret):
            print(f'tern node insert returned bin node, a quat node split, merge')
            print(f'tern -> quat: bin {ret}')
            bounds = [ret.data, self.actual.lower, self.actual.upper]
            s = min(bounds)
            l = max(bounds)
            m_bound = bounds
            for x in set(m_bound).intersection([s, l]):
              m_bound.remove(x)
            print(f'middle {m_bound[0]}')
            node = QuaternaryNode([s, m_bound[0], l])
            print(f'new root without children yet: {node}')
            node.ls = self.actual.left
            node.gs_lm = self.actual.middle
            node.gm_ll = ret.left
            node.gl = ret.right
            self.actual = node
            self.insert(data) 
    elif (isinstance(self.actual, QuaternaryNode)):
      if (self.actual.is_leaf()):
        print(f'need to split quat node before addition {self.actual}')
        print(f'actual is leaf, splitting')
        return split_quat(self.actual)
      else:
        print(f'quat node is not a leaf')
        node = None
        if (data < self.actual.s):
          node = self.actual.ls
          print(f'node {node}')
          ret = node.insert(data)
          if (ret):
            print(f'quat node insert ret {ret}')
        elif (data > self.actual.s and data < self.actual.m):
          node = self.actual.gs_lm
          print(f'node {node}')
          ret = node.insert(data)
          if (ret):
            print(f'quat node insert ret {ret}')
        elif (data > self.actual.m and data < self.actual.l):
          node = self.actual.gm_ll
          print(f'node {node}')
          ret = node.insert(data)
          if (ret):
            print(f'quat node insert ret {ret}')
        elif (data > self.actual.l):
          node = self.actual.gl
          print(f'node {node}')
          ret = node.insert(data)
          if (ret):
            print(f'quat node insert ret {ret}')
      # print(f'after split: {self.actual}')
      # print(f'insert data into new root')
      # self.insert(data)

  