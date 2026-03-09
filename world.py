# world.py
import random
from config import *

class World:
    def __init__(self):
        self.rows = HEIGHT_CELLS
        self.cols = WIDTH_CELLS
        self.grid = []
        self.plant_age = [[-1 for _ in range(self.cols)] for _ in range(self.rows)]
        self.generate_world()

    def generate_world(self):
        self.grid = []
        for y in range(self.rows):
            row = []
            for x in range(self.cols):
                r = random.random()
                if r < 0.1:
                    row.append(TREE)
                elif r < 0.2:
                    row.append(STONE)
                else:
                    row.append(EMPTY)
            self.grid.append(row)

    def get_cell(self, x, y):
        if 0 <= x < self.cols and 0 <= y < self.rows:
            return self.grid[y][x]
        return None

    def set_cell(self, x, y, value):
        if 0 <= x < self.cols and 0 <= y < self.rows:
            self.grid[y][x] = value

    def update_plants(self):
        """Обновляет возраст растений и их стадии"""
        for y in range(self.rows):
            for x in range(self.cols):
                cell = self.grid[y][x]
                if cell in (STAGE_1, STAGE_2, STAGE_3, PLANTED):
                    self.plant_age[y][x] += 1
                    age = self.plant_age[y][x]
                    
                    if age == 50: self.grid[y][x] = STAGE_2
                    elif age == 100: self.grid[y][x] = STAGE_3
                    elif age >= GROWTH_TIME: self.grid[y][x] = PLANTED

    def spread_forest(self, chance=0.02):
        """Распространение деревьев"""
        new_trees = []
        for y in range(self.rows):
            for x in range(self.cols):
                if self.grid[y][x] == TREE:
                    if random.random() < chance:
                        neighbors = [(x+2, y), (x-2, y), (x, y+2), (x, y-2)]
                        random.shuffle(neighbors)
                        for nx, ny in neighbors:
                            if 0 <= nx < self.cols and 0 <= ny < self.rows:
                                if self.grid[ny][nx] == EMPTY:
                                    new_trees.append((nx, ny))
                                    break
        for (x, y) in new_trees:
            self.grid[y][x] = TREE

    def random_spawn(self):
        """Случайное появление дерева"""
        if random.random() < 0.001:
            ry, rx = random.randint(0, self.rows - 1), random.randint(0, self.cols - 1)
            if self.grid[ry][rx] == EMPTY:
                self.grid[ry][rx] = TREE