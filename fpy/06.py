from itertools import accumulate, product, repeat


def campaign_states(territory, landing):
    def neighbors(position):
        x, y = position
        return {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)}

    def capture_day(controlled, _):
        adjacent = set().union(*map(neighbors, controlled))
        # красиво, но супер не оптимально
        return controlled | (adjacent & territory)

    yield from accumulate(repeat(None), capture_day, initial=landing)


def ConquestCampaign(N: int, M: int, L: int, battalion: list[int]) -> int:
    territory = frozenset(product(range(1, N + 1), range(1, M + 1)))
    landing = frozenset(zip(battalion[: 2 * L : 2], battalion[1 : 2 * L : 2]))
    states = campaign_states(territory, landing)
    return next(filter(lambda entry: entry[1] == territory, enumerate(states, 1)))[0]


territory = frozenset(product(range(1, 4), range(1, 5)))
states = campaign_states(territory, frozenset({(2, 2), (3, 4)}))
first_day = next(states)
second_day = next(states)
third_day = next(states)
# print(len(first_day), len(second_day), len(third_day))  # 2 8 12

# print(ConquestCampaign(N=3, M=4, L=2, battalion=[2, 2, 3, 4]))  # 3
