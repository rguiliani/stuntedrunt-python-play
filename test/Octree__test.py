from ..src.trees.Octree import Octree

def test_it_can_create_octree():
  tree = Octree((0, 0, 0, 10))
  point = (5, 5, 5)
  tree.insert(tree.root, point, "Data1")
  assert tree.root.data == "Data1"

def test_subdivision():
  tree = Octree((0, 0, 0, 10))
  tree.insert(tree.root, (3, 3, 3), "Data1")
  tree.insert(tree.root, (7, 7, 7), "Data2")
  assert tree.root.is_leaf() == False
  assert tree.root.children[0].data == "Data1"
  assert tree.root.children[7].data == "Data2"

def test_multiple_insertions():
  tree = Octree((0, 0, 0, 10))
  points = [(1, 1, 1), (9, 9, 9), (1, 9, 1), (9, 1, 9)]
  data_labels = []
  for i, point in enumerate(points):
    data_label = f'Data{i}'
    data_labels.append(data_label)
    tree.insert(tree.root, point, data_label)

  assert tree.root.children[0] is not None and tree.root.children[0].data == data_labels[0], "Point (1, 1, 1) is not in the correct octant"
  assert tree.root.children[7] is not None and tree.root.children[7].data == data_labels[1], "Point (9, 9, 9) is not in the correct octant"
  assert tree.root.children[2] is not None and tree.root.children[2].data == data_labels[2], "Point (1, 9, 1) is not in the correct octant"
  assert tree.root.children[5] is not None and tree.root.children[5].data == data_labels[3], "Point (9, 1, 9) is not in the correct octant"

def test_boundary_conditions():
  tree = Octree((0, 0, 0, 10))
  boundary_points = [(5, 5, 0), (5, 5, 10), (0, 5, 5), (10, 5, 5)]
  for point in boundary_points:
    tree.insert(tree.root, point, "BoundaryData")
  
## what should happen here?
## reject or adjust?
def test_outside_root_region():
    tree = Octree((0, 0, 0, 10))
    outside_point = (-1, -1, -1)
    tree.insert(tree.root, outside_point, "OutsideData")

