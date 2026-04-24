from .Iterable import Iterable
from ..queues.Queue import FIFO

class IterableList(FIFO, Iterable):
  def __init__(self) -> None:
    super().__init__()

  def hasNext(self) -> bool:
    return self.getBack() != None
  
  def next(self):
    return self.pop()