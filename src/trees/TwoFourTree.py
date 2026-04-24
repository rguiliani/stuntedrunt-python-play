from .TernaryNode import TernaryNode
from .BinaryNode import BinaryNode
from .QuaternaryNode import QuaternaryNode
from .TwoFourNode import TwoFourNode

class TwoFourTree():
  def __init__(self) -> None:
    self.root = None

  def add(self, data):
    print(f'inserting data {data}')
    if (self.root == None):
      print(f'starting root with: {data}')
      self.root = TwoFourNode(data)
    else:
      print(f'root exists {self.root.actual}')
      ret = self.root.insert(data)
      if (ret and isinstance(ret, BinaryNode)):
        print(f'got a bin node in return {ret}')
        self.root.actual = ret
        self.root.insert(data)