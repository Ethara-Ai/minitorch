import random

import chalk as ch
from chalk import (
    Trail,
    empty,
    make_path,
    path,
    place_on_path,
    rectangle,
    unit_x,
    unit_y,
)
from colour import Color
from drawing import aqua, black, lightblue, lightred

import minitorch

random.seed(10)

s = minitorch.datasets["Simple"](10)
spl = minitorch.datasets["Split"](10)


def base_model(x1, x2):
    return 1 if x1 + x2 > 1.0 else -1


s1 = [s.X[i] for i in range(len(s.y)) if base_model(*s.X[i]) < 0]
s2 = [s.X[i] for i in range(len(s.y)) if base_model(*s.X[i]) > 0]
s.y = [1 if base_model(*s.X[i]) > 0 else -1 for i in range(len(s.y))]
d = spl
s1_hard = [d.X[i] for i in range(len(d.y)) if d.y[i] == 0]
s2_hard = [d.X[i] for i in range(len(d.y)) if d.y[i] == 1]


def show(model):
    "Plot over model"
    pass


def circle_mark():
    pass


def origin():
    pass


def axes():
    pass


def d_mark():
    # big = Primitive.from_shape(Path.polygon(4, 2)).fill_color(papaya).line_width(0.1)
    # small = Primitive.from_shape(Path.polygon(4, 1).reverse()).line_width(0.1)
    pass


def x_mark():
    pass

    # big = rectangle(2, 1).fill_color(black).line_width(0)
    # small = rectangle(1.5, 0.5).fill_color(Color("red")).line_width(0)
    # def make_x(d):
    #     return d.rotate_by(0.25 / 2)  + d.rotate_by(-0.25 / 2)
    # return (make_x(big) + make_x(small)).scale_uniform_to_x(0.1)


def points(m, pts):
    pass


def draw_below(fn):
    pass


def split_graph(circles, crosses, show_origin=True):
    pass


def quad(fn, c1, c2):
    """
    Quad draws in an arbitrary contour surface.
    """
    pass


def draw_graph(f, c1=lightred, c2=lightblue):
    pass


def compare(m1, m2):
    pass


def with_points(pts1, pts2, b):
    "Draw a picture showing line to boundary"
    pass


def graph(fn, xs=[], os=[], width=4, offset=0, c=Color("red")):
    "Draw a graph with points on it"
    pass


def show_loss(full_loss):
    pass


def draw_with_hard_points(model, c1=None, c2=None):
    pass
