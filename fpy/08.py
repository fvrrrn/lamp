from itertools import chain
from operator import mul, sub


def odometer(oksana: list[int]) -> int:
    velocities = oksana[::2]
    elapsed_hours = oksana[1::2]
    durations = map(sub, elapsed_hours, chain([0], elapsed_hours))
    return sum(map(mul, velocities, durations))


assert odometer([10, 1, 20, 2]) == 30
assert odometer([15, 1, 25, 2, 30, 3, 10, 5]) == 90
assert odometer([40, 3]) == 120
