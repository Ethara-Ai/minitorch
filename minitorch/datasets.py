import math
import random
from dataclasses import dataclass
from typing import List, Tuple


def make_pts(N: int) -> List[Tuple[float, float]]:
    pass


@dataclass
class Graph:
    N: int
    X: List[Tuple[float, float]]
    y: List[int]


def simple(N: int) -> Graph:
    pass


def diag(N: int) -> Graph:
    pass


def split(N: int) -> Graph:
    pass


def xor(N: int) -> Graph:
    pass


def circle(N: int) -> Graph:
    pass


def spiral(N: int) -> Graph:
    pass


datasets = {
    "Simple": simple,
    "Diag": diag,
    "Split": split,
    "Xor": xor,
    "Circle": circle,
    "Spiral": spiral,
}
