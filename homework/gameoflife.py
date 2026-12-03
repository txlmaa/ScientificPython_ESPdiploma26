# ============================================================
# Author: Telma Contreras
# Exercise: Conway's Game of Life.
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

GREEN = ListedColormap(["#283747", "#F4B6C2"])


class GoF:
    def __init__(self, filename):
        self.field = np.loadtxt(filename).T
        self.new_field = np.zeros_like(self.field)
        self.N, self.M = self.field.shape
        self.generation = 0

    def show(self):
        plt.imshow(self.field, cmap=GREEN, vmin=0, vmax=1)
        plt.title(f"generation {self.generation}")
        plt.show()


    def check_life(self, value, nsum):
        if value == 1 and (nsum == 2 or nsum == 3):
            return 1
        elif value == 0 and nsum == 3:
            return 1
        else:
            return 0

    def evolve(self):
        self.new_field.fill(0)

        for i in range(1, self.N - 1):
            for j in range(1, self.M - 1):
                nsum = (
                    self.field[i-1, j-1]
                    + self.field[i-1, j]
                    + self.field[i-1, j+1]
                    + self.field[i, j-1]
                    + self.field[i, j+1]
                    + self.field[i+1, j-1]
                    + self.field[i+1, j]
                    + self.field[i+1, j+1]
                )

                self.new_field[i, j] = self.check_life(
                    self.field[i, j], nsum
                )

        self.field, self.new_field = self.new_field, self.field
        self.generation = self.generation + 1

    def run(self, nsteps):
        for step in range(nsteps):
            self.evolve()

    def save_gif(self, filename, nsteps, fps=5):
        fig, ax = plt.subplots()
        image = ax.imshow(self.field, cmap=GREEN, vmin=0, vmax=1)

        def update(frame):
            if frame > 0:
                self.evolve()

            image.set_data(self.field)
            ax.set_title(f"generation {self.generation}")
            return [image]

        anim = animation.FuncAnimation(
            fig, update,
            frames=nsteps + 1,
            interval=1000 / fps
        )

        anim.save(filename, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)

game = GoF("data/ships.txt")
game.save_gif("ships.gif", 30)

