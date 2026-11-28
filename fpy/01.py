# %% Imports

from pymonad.tools import curry


# %% Declarations
@curry(2)
def add(x, y):
    return x + y


add(2, 3)  # 5


def add_3(x, y, z):
    return x + y + z


def my_curry(f):
    def inner(*prev_args):
        if len(prev_args) == f.__code__.co_argcount:
            return f(*prev_args)

        return lambda *next_args: inner(*prev_args, *next_args)

    return inner


curried_add_3 = my_curry(add_3)
assert curried_add_3(2)(3, 5) == 10
assert curried_add_3(2, 3)(5) == 10
assert curried_add_3(2)(3)(5) == 10


def first_step(greeting: str, delimiter: str, name: str, exclamation: str):
    return greeting + delimiter + name + exclamation


final = my_curry(first_step)("Hello")(",")("!")
assert final("Petya") == "Hello,!Petya"


def final_step_curry(f):
    def inner(*prev_args):
        if len(prev_args) == f.__code__.co_argcount:
            return f(prev_args[0], prev_args[1] + " ", prev_args[3], prev_args[2])

        return lambda *next_args: inner(*prev_args, *next_args)

    return inner


final = final_step_curry(first_step)("Hello")(",")("!")
assert final("Petya") == "Hello, Petya!"
