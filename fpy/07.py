from collections.abc import Iterable
from functools import reduce
from math import inf
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from _typeshed import SupportsAllComparisons


def second_max[T: SupportsAllComparisons](nums: Iterable[T]) -> T:
    def step(acc: tuple[T, T], x: T) -> tuple[T, T]:
        first, second = acc
        if x >= first:
            return x, first
        return first, max(second, x)

    # питон как обычно
    return reduce(step, nums, (-inf, -inf))[1]  # type: ignore Expected `(tuple[T@second_max, T@second_max] | tuple[float, float], T@second_max, /) -> tuple[T@second_max, T@second_max] | tuple[float, float]`, found `def step(acc: tuple[T@second_max, T@second_max], x: T@second_max) -> tuple[T@second_max, T@second_max]`


assert second_max([5, 4, 3, 2, 5]) == 5
assert second_max([5, 4, 3, 2, 1]) == 4
assert second_max([-3, -1, -2]) == -2
