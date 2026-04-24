from pprint import pprint

class SnapshotArray:
  def __init__(self, length) -> None:
    self.current = [0] * length
    self.snapshots = []
  def set(self, index, val):
    self.current[index] = val
  def snap(self):
    self.snapshots.append(self.current.copy())
    return len(self.snapshots) - 1
  def get(self, index, snap_id = None):
    print(f'getting snap_id: {snap_id}')
    if (snap_id != None):
      pprint(self.snapshots[snap_id])
      return self.snapshots[snap_id][index]
    else:
      return self.current[index]