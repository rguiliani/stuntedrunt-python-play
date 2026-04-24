class OctreeNode:
  def __init__(self, region, parent=None, data=None):
    self.region = region
    self.parent = parent
    self.children = [None] * 8
    self.data = data

  def is_leaf(self):
    return all(child is None for child in self.children)

class Octree:
  def __init__(self, root_region):
    self.root = OctreeNode(root_region)

  def insert(self, node, point, data):
    if node.is_leaf():
      if node.data is None:
        node.data = data
      else:
        self.subdivide(node)
        self.insert(node, point, data)
    else:
      octant = self.find_octant(node.region, point)
      if node.children[octant] == None:
        new_region = self.compute_new_region(node.region, octant)
        node.children[octant] = OctreeNode(new_region, parent=node)
      self.insert(node.children[octant], point, data)

  def find_octant(self, region, point):
    x, y, z, size = region
    mid_x, mid_y, mid_z = x + size / 2, y + size / 2, z + size / 2
    octant = 0
    if point[0] > mid_x:
      octant |= 4
    if point[1] > mid_y:
      octant |= 2
    if point[2] > mid_z:
      octant |= 1
    return octant

  def compute_new_region(self, region, octant):
    x, y, z, size = region
    new_size = size / 2
    new_x = x + new_size * (octant & 4 > 0)
    new_y = y + new_size * (octant & 2 > 0)
    new_z = z + new_size * (octant & 1 > 0)
    return (new_x, new_y, new_z, new_size)

  def subdivide(self, node):
    for i in range(8):
      new_region = self.compute_new_region(node.region, i)
      node.children[i] = OctreeNode(new_region, parent=node)
    if node.data != None:
      existing_data = node.data
      node.data = None
      self.insert(node, (node.region[0], node.region[1], node.region[2]), existing_data)