import networkx as nx

import minitorch

if hasattr(minitorch, "Scalar"):
    Scalar = minitorch.Scalar
else:
    Scalar = None


def build_expression(code):
    pass


def build_tensor_expression(code):

    pass


class GraphBuilder:
    def __init__(self):
        self.op_id = 0
        self.hid = 0
        self.intermediates = {}

    def get_name(self, x):
        pass

    def run(self, final):
        pass
