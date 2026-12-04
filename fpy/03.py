from pymonad.list import ListMonad
from pymonad.maybe import Just, Nothing
from pymonad.tools import curry


def neg(x):
    return -x


@curry(2)
def add(a, b):
    return a + b


def add10(maybe_x):
    return maybe_x.map(add(10))


# Diagnostics:
# Argument to function `ListMonad` is incorrect: Expected `list[Unknown]`, found `Literal[1]` [invalid-argument-type]
# list.py:97:5: Function defined here
# list.py:97:15: Parameter declared here
ListMonad(1, 2, 3, 4).map(neg)  # [-1, -2, -3, -4]


add10(Just(1))  # Just(11)
add10(ListMonad(1, 2, 3, 4))  # [11, 12, 13, 14]
# TypeError: unsupported operand type(s) for +: 'int
# ' and 'Maybe'
# add10(ListMonad(Nothing, 2, 3, 4))
# add10(ListMonad(Just(1), Just(2), Nothing, Just(4)))  # [11, 12, 13, 14]
add10(Nothing)  # Nothing
