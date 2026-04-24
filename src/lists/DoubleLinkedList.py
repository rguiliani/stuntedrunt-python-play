import uuid
from ..Node import Node

class DoubleLinkedList:
  def __init__(self) -> None:
    self.items = dict()
    self.current = None
    self.tail = None

  def get_root_node(self):
    return self.tail
  
  def get_by_id(self, id):
    return self.items[id]
  
  def is_empty(self):
    return self.current == None and self.tail == None
  
  def get_current(self):
    return self.get_by_id(self.current).data

  def display(self):
    print('current: ' + str(self.current))
    print('tail: ' + str(self.tail))
    for item in self.items.items():
      print(f'{item[0]}: {item[1]}')

  def insertAfter(self, id, data):
    nextId = uuid.uuid4()
    next = LListNode(data)
    next.previous = id
    obj = self.items[id]
    oldNext = obj.next
    next.next = oldNext
    self.items[nextId] = next
    if (oldNext):
      self.items[oldNext].previous = nextId
    self.items[id].next = nextId
    self._set_current(id, nextId)
    return nextId

  def insertBefore(self, id, data):
    nextId = uuid.uuid4()
    next = LListNode(data)
    next.next = id
    obj = self.items[id]
    oldPrev = obj.previous
    next.previous = oldPrev
    self.items[nextId] = next
    if (oldPrev):
      self.items[oldPrev].next = nextId
    self.items[id].previous = nextId
    self._set_tail(id, nextId)
    return nextId

  def insert(self, data):
    '''
    insert algorithm:
      hash/id the incoming node
      set the next current value to the ternary operation next -> prev -> None
    '''
    nextId = uuid.uuid4()
    next = LListNode(data)
    next.previous = self.current
    self.items[nextId] = next

    if (self.current != None):
      self.items[self.current].next = nextId
      self.current = nextId
    else:
      self.tail = nextId
      self.current = nextId

    return nextId

  def _set_tail(self, id, nextId, prevId = None):
    if (self.tail == id):
      if (nextId):
        self.tail = nextId
      else:
        self.tail = None

  def _set_current(self, id, nextId, prevId = None):
    if (self.current == id):
      if (nextId):
        self.current = nextId
      elif (prevId):
        self.current = prevId
      else:
        self.current = None

  def remove(self, id):
    obj = self.items[id]
    self.items.__delitem__(id)

    prevId = obj.previous
    nextId = obj.next

    self._set_current(id, nextId, prevId)

    self._set_tail(id, nextId, prevId)
  
    if (prevId):
      self.items[prevId].next = nextId
    if (nextId):
      self.items[nextId].previous = prevId

    return obj.data

class LListNode(Node):
  def __init__(self, data):
    super().__init__(data)
    self.previous = None
    self.next = None
  
  def __str__(self) -> str:
    return str(dict({'data': self.data, 'previous': str(self.previous), 'next': str(self.next) }))
