# type: ignore

from typing import Callable, Generic, Iterable, Tuple, TypeVar

import minitorch.operators as operators

A = TypeVar("A")


class MathTest(Generic[A]):
    @staticmethod
    def neg(a: A) -> A:
        "Negate the argument"
        pass

    @staticmethod
    def addConstant(a: A) -> A:
        "Add contant to the argument"
        pass

    @staticmethod
    def square(a: A) -> A:
        "Manual square"
        pass

    @staticmethod
    def cube(a: A) -> A:
        "Manual cube"
        pass

    @staticmethod
    def subConstant(a: A) -> A:
        "Subtract a constant from the argument"
        pass

    @staticmethod
    def multConstant(a: A) -> A:
        "Multiply a constant to the argument"
        pass

    @staticmethod
    def div(a: A) -> A:
        "Divide by a constant"
        pass

    @staticmethod
    def inv(a: A) -> A:
        "Invert after adding"
        pass

    @staticmethod
    def sig(a: A) -> A:
        "Apply sigmoid"
        pass

    @staticmethod
    def log(a: A) -> A:
        "Apply log to a large value"
        pass

    @staticmethod
    def relu(a: A) -> A:
        "Apply relu"
        pass

    @staticmethod
    def exp(a: A) -> A:
        "Apply exp to a smaller value"
        pass

    @staticmethod
    def explog(a: A) -> A:
        pass

    @staticmethod
    def add2(a: A, b: A) -> A:
        "Add two arguments"
        pass

    @staticmethod
    def mul2(a: A, b: A) -> A:
        "Mul two arguments"
        pass

    @staticmethod
    def div2(a: A, b: A) -> A:
        "Divide two arguments"
        pass

    @staticmethod
    def gt2(a: A, b: A) -> A:
        pass

    @staticmethod
    def lt2(a: A, b: A) -> A:
        pass

    @staticmethod
    def eq2(a: A, b: A) -> A:
        pass

    @staticmethod
    def sum_red(a: Iterable[A]) -> A:
        pass

    @staticmethod
    def mean_red(a: Iterable[A]) -> A:
        pass

    @staticmethod
    def mean_full_red(a: Iterable[A]) -> A:
        pass

    @staticmethod
    def complex(a: A) -> A:
        pass

    @classmethod
    def _tests(
        cls,
    ) -> Tuple[
        Tuple[str, Callable[[A], A]],
        Tuple[str, Callable[[A, A], A]],
        Tuple[str, Callable[[Iterable[A]], A]],
    ]:
        """
        Returns a list of all the math tests.
        """
        one_arg = []
        two_arg = []
        red_arg = []
        for k in dir(MathTest):
            if callable(getattr(MathTest, k)) and not k.startswith("_"):
                base_fn = getattr(cls, k)
                # scalar_fn = getattr(cls, k)
                tup = (k, base_fn)
                if k.endswith("2"):
                    two_arg.append(tup)
                elif k.endswith("red"):
                    red_arg.append(tup)
                else:
                    one_arg.append(tup)
        return one_arg, two_arg, red_arg

    @classmethod
    def _comp_testing(cls):
        one_arg, two_arg, red_arg = cls._tests()
        one_argv, two_argv, red_argv = MathTest._tests()
        one_arg = [(n1, f2, f1) for (n1, f1), (n2, f2) in zip(one_arg, one_argv)]
        two_arg = [(n1, f2, f1) for (n1, f1), (n2, f2) in zip(two_arg, two_argv)]
        red_arg = [(n1, f2, f1) for (n1, f1), (n2, f2) in zip(red_arg, red_argv)]
        return one_arg, two_arg, red_arg


class MathTestVariable(MathTest):
    @staticmethod
    def inv(a):
        pass

    @staticmethod
    def sig(x):
        pass

    @staticmethod
    def log(x):
        pass

    @staticmethod
    def relu(x):
        pass

    @staticmethod
    def exp(a):
        pass

    @staticmethod
    def explog(a):
        pass

    @staticmethod
    def sum_red(a):
        pass

    @staticmethod
    def mean_red(a):
        pass

    @staticmethod
    def mean_full_red(a):
        pass

    @staticmethod
    def eq2(a, b):
        pass

    @staticmethod
    def gt2(a, b):
        pass

    @staticmethod
    def lt2(a, b):
        pass

    @staticmethod
    def complex(a):
        pass
