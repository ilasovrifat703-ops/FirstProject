import random


class Maze:
    """
    Класс для создания и хранения лабиринта.

    Лабиринт генерируется случайным образом с помощью алгоритма
    поиска в глубину (DFS) с возвратом назад.
    """

    WALL = '\u2588'
    EXIT = '\u2605'

    def __init__(self, width, height):
        """
        Инициализирует лабиринт заданного размера.

        Создаёт сетку, заполненную стенами, и задаёт начальную
        позицию для генерации лабиринта.

        Args:
            width: Ширина лабиринта.
            height: Высота лабиринта.
        """

        self.width = width
        self.height = height
        self.grid = [[self.WALL for x in range(width)] for y in range(height)]
        self.grid[1][1] = ' '
        self.stack = [(1,1)]

    def generate_maze(self):
        """
        Генерирует случайный лабиринт.

        Использует алгоритм поиска в глубину: выбирает случайное
        направление, прокладывает проход и возвращается назад,
        если дальнейшее движение невозможно.

        После завершения генерации устанавливает выход
        в правом нижнем углу лабиринта.

        Returns:
            None
        """
        directions = [(2,0), (0,2), (-2,0), (0,-2)]

        while self.stack:
            x, y = self.stack[-1]
            random.shuffle(directions)
            is_found = False

            for dx, dy in directions:
                new_x = x + dx
                new_y = y + dy
                if (0 < new_x < self.width - 1
                        and 0 < new_y < self.height - 1
                        and self.grid[new_y][new_x] == self.WALL):
                    is_found = True
                    self.grid[y + dy // 2][x + dx // 2] = ' '
                    self.grid[new_y][new_x] = ' '
                    self.stack.append((new_x, new_y))
                    break

            if not is_found:
                self.stack.pop()

        self.grid[self.height - 2][self.width - 2] = self.EXIT
        self.grid[1][1] = 'S'