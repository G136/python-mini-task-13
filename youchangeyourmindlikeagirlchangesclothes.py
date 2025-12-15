import numpy as np
import matplotlib.pyplot as plt

import copy
from time import perf_counter as ANDTIME


def dish_count_neighbors(dish, cell_x, cell_y):
    count = 0

    for offset_x in range(-1, 2):
        for offset_y in range(-1, 2):
            if offset_x == offset_y == 0:
                continue

            wrapped_x = (dish_dimensions + cell_x + offset_x) % dish_dimensions
            wrapped_y = (dish_dimensions + cell_y + offset_y) % dish_dimensions

            count += dish[wrapped_x][wrapped_y]

    return count

def dish_live(dish):
    dish_next = copy.deepcopy(dish)

    for cell_x in range(dish_dimensions):
        for cell_y in range(dish_dimensions):
            nc = dish_count_neighbors(dish, cell_x, cell_y);

            if dish[cell_x][cell_y]: # (alive)
                dish_next[cell_x][cell_y] = nc in (2, 3)
            else: # (dead)
                dish_next[cell_x][cell_y] = nc == 3;

    return dish_next

def show_dish(dish):
    plt.imshow(dish, cmap='gray')
    plt.show()


dish_dimensions = 256
dish_lifespan = 64
density = 0.15


np_dish = np.random.rand(dish_dimensions, dish_dimensions) <= density
py_dish = list(np_dish)


py_start = ANDTIME()
for _ in range(dish_lifespan):
    py_dish = dish_live(py_dish)

print(f"PYTHON TIME: {ANDTIME() - py_start}")


np_start = ANDTIME()
for _ in range(dish_lifespan):
    np_dish = dish_live(np_dish)

print(f"NUMPY TIME: {ANDTIME() - np_start}")

# (slightly slower)
# well well well
# looks like the verdict is: numpy SUCKS

show_dish(py_dish)
