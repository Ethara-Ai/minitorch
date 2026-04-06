import numpy as np
import plotly.graph_objects as go

x = [1, 2, 1, 2, 1, 2]
y = [1, 1, 2, 2, 3, 3]
x1 = np.array(list(map(lambda x: x + 3, x))).ravel()
y1 = y.copy()
x2 = np.array(list(map(lambda x: x1 + 3, x))).ravel()
y2 = y.copy()
initial_matrix = np.vstack(
    [
        np.hstack([[1, 1, 1, 1, 1], np.ones(5) * 2]),
        np.array([1, 2, 3, 4, 5, 1, 2, 3, 4, 5]),
    ]
)
axis_default = ["i", "k", "j"]


def permute(mat, x, y):
    pass


def plot_matrix(x, y, title, w=300, h=500, bg="white"):
    pass


def plot_map():

    pass


def plot_zip():

    pass


def plot_reduce():

    pass


def plot_tensor(x, y, z, active=5):
    pass


def tensor_figure(
    x,
    y,
    z,
    active,
    title,
    xr=None,
    yr=None,
    zr=None,
    axisTitles=axis_default,
    slider=True,
    eye=dict(x=2.8, y=1.6, z=1.6),
    show_fig=True,
):
    pass
