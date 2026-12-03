import numpy as np
from matplotlib import pyplot as plt


def new_pole(pole):
    n = np.zeros((rows + 2, cols + 2), dtype=int)
    new_p = n.copy()
    for i in range(rows - 2):
        for j in range(cols - 2):
            n[i + 1, j + 1] = pole[i : i + 3, j : j + 3].sum() - pole[i + 1, j + 1]
    mask = (n == 3) | ((pole == 1) & (n == 2))
    new_p[mask] = 1
    return new_p


rows, cols = 50, 100
pole = np.random.randint(0, 2, (rows, cols))
img = plt.imshow(pole, cmap="binary")
while True:
    plt.pause(0.1)
    pole = new_pole(pole)
    img.set_data(pole)
