from pymonad.maybe import Just, Maybe, Nothing


def add_birds(change: int):
    def step(balance: tuple[int, int]):
        left, right = balance
        if change >= 0:
            left += change
        else:
            right -= change
        return Nothing if abs(left - right) > 4 else Just((left, right))

    return step


banana = lambda _: Nothing


def show(maybe: Maybe):
    # match-case не работает, потому что Just это функция :\
    if maybe.is_just():
        left, right = maybe.value
        print(f"left={left}, right={right}")
    else:
        print("drop")


assert Just((0, 0)).bind(add_birds(2)).bind(add_birds(-2)).bind(add_birds(2)) == Just(
    (4, 2)
)

assert (
    Just((0, 0)).bind(add_birds(2)).bind(add_birds(5)).bind(add_birds(-1)).is_nothing()
    == True
)
assert (
    Just((0, 0))
    .bind(add_birds(2))
    .bind(banana)
    .bind(add_birds(5))
    .bind(add_birds(-1))
    .is_nothing()
    == True
)
