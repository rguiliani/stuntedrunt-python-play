from .DoubleLinkedList import DoubleLinkedList

class SortedList():
  def __init__(self, comparator) -> None:
    super().__init__()
    self.q = DoubleLinkedList()
    self.comp_fn = comparator

  def _get_node_before(self, data):
        prev_id = None
        curr_id = self.q.tail

        while curr_id:
            curr_node = self.q.get_by_id(curr_id)
            if curr_node:
                if self.comp_fn(data, curr_node.data):
                  return prev_id
                prev_id = curr_id
                curr_id = curr_node.next
            else:
                break
        return prev_id

  def add(self, data):
    if (self.q.is_empty()):
      return self.q.insert(data)
    else:
      prevId = self._get_node_before(data)
      return self.q.insertAfter(prevId, data)
    
  def _get_next(self, id):
    return self.q.get_by_id(id).next

  def get_position(self, data):
    ret = None
    id = self.q.current
    while(ret == None):
      curr = self.q.get_by_id(id)
      if (curr):
        # print(f'check curr for data: {curr.data} {data}')
        if (curr.data == data):
          # print('data matches')
          return id
        else:
          id = self.q.get_by_id(id).previous
      else:
        break
    return ret

  def get_entry(self, position):
    return self.q.get_by_id(position)