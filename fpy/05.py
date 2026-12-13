from collections.abc import Callable
from dataclasses import dataclass

from pymonad.state import State
from pymonad.tools import curry


@dataclass(frozen=True)
class MyState[S, A]:
    run: Callable[[S], tuple[A, S]]

    def bind[B](self, next_step: Callable[[A], "MyState[S, B]"]) -> "MyState[S, B]":
        def combined(state: S) -> tuple[B, S]:
            value, new_state = self.run(state)
            return next_step(value).run(new_state)

        return MyState(combined)

    def __rshift__[B](
        self, next_step: Callable[[A], "MyState[S, B]"]
    ) -> "MyState[S, B]":
        return self.bind(next_step)

    @staticmethod
    def pure(value: A) -> "MyState[S, A]":
        return MyState(lambda state: (value, state))


@curry(2)
def reserve_seats(requested_count: int, reserved_seats: list[str]):
    def allocate_seats(available_seats):
        assigned_seats = available_seats[:requested_count]
        return reserved_seats + assigned_seats, available_seats[requested_count:]

    return State(allocate_seats)


reservation = (
    State.insert([])
    .then(reserve_seats(2))
    .then(reserve_seats(1))
    .then(reserve_seats(2))
)
reservation.run(["A1", "A2", "A3", "A4", "A5", "A6"])

# ---- а что если


def increment() -> MyState[int, str]:
    return MyState(lambda count: ("увеличили", count + 1))


program = increment() >> (
    lambda first: increment() >> (lambda second: MyState.pure((first, second)))
)

print(program.run(0))


def add_one(value: int) -> MyState[int, int]:
    return MyState(lambda counter: (value + 1, counter + 1))


program = MyState.pure(10) >> add_one >> add_one
print(program.run(0))
