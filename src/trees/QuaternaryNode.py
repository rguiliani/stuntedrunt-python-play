from .Tree import TreeNodeInterface

class QuaternaryNode(TreeNodeInterface):
  def __init__(self, items = []) -> None:
    self.s = items[0]
    self.m = items[1]
    self.l = items[2]

    self.ls = None
    self.gs_lm = None
    self.gm_ll = None
    self.gl = None

  def is_leaf(self):
    return (self.ls == None and
            self.gs_lm == None and
            self.gm_ll == None and
            self.gl == None)

  def __str__(self) -> str:
    return f'>>>{{QuaternaryNode S:{self.s} M:{self.m} L:{self.l} LS:{self.ls} GS_LM:{self.gs_lm} GM_LL:{self.gm_ll} GL:{self.gl}}}'