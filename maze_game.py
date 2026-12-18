import random
import time
import curses


class Maze:
    WALL = '\u2588'
    EXIT = '\u2605'

    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[self.WALL for x in range(width)] for y in range(height)]
        self.grid[1][1] = ' '
        self.stack = [(1,1)]

    def generate_maze(self):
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


class Player:
    def __init__(self):
        self.steps = 0
        self.x = 1
        self.y = 1

    def move(self, dx, dy, maze):
        new_x = self.x + dx
        new_y = self.y + dy

        if maze.grid[new_y][new_x] != maze.WALL:
            self.x = new_x
            self.y = new_y
            self.steps += 1


class Controls:
    def __init__(self):
        self.controls = {
            'w': (0, -1),
            's': (0, 1),
            'a': (-1, 0),
            'd': (1, 0)
        }

    def get_direction(self, key):
        return self.controls.get(key)

    def change_key(self, new_key, old_key):
        self.controls[new_key] = self.controls.pop(old_key)

class GameRenderer:
    PLAYER = '\u25C9'

    def __init__(self, stdscr):
        self.stdscr = stdscr
        self.setup_colors()
        self.selected_menu_item = 0
        self.selected_difficulty = 0

    def setup_colors(self):
        curses.start_color()
        curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)

    def draw_maze(self, maze, player):
        self.stdscr.erase()
        for y_coord in range(len(maze.grid)):
            for x_coord in range(len(maze.grid[0])):
                if x_coord == player.x and y_coord == player.y:
                    symbol = self.PLAYER
                else:
                    symbol = maze.grid[y_coord][x_coord]

                if symbol == maze.WALL:
                    color = curses.color_pair(1)
                elif symbol == maze.EXIT:
                    color = curses.color_pair(3)
                else:
                    color = curses.color_pair(2)

                self.stdscr.addstr(y_coord, x_coord, symbol, color)

        self.stdscr.refresh()

    def get_key(self):
        key = self.stdscr.getch()
        return chr(key).lower()

    def handle_menu_input(self):
        key = self.stdscr.getch()

        if key == curses.KEY_UP:
            self.selected_menu_item -= 1

        elif key == curses.KEY_DOWN:
            self.selected_menu_item += 1

        self.selected_menu_item = max(0, min(self.selected_menu_item, 2))

        if key == 10:
            return self.selected_menu_item

        return None

    def draw_main_menu(self, completed_levels, total_steps):
        menu_items = ["НОВАЯ ИГРА", "УПРАВЛЕНИЕ", "ВЫХОД"]
        self.stdscr.erase()
        self.stdscr.addstr(2, 5, "NEON MAZE", curses.color_pair(1))
        self.stdscr.addstr(4, 5, "ПРОГРЕСС", curses.color_pair(2))
        self.stdscr.addstr(5, 5, f"Пройдено уровней: {completed_levels}")
        self.stdscr.addstr(6, 5, f"Всего шагов: {total_steps}")

        for i, item in enumerate(menu_items):
            if i == self.selected_menu_item:
                color = curses.color_pair(3)
            else:
                color = curses.color_pair(2)
            self.stdscr.addstr(9 + i, 5, item, color)

        self.stdscr.refresh()

    def handle_difficulty_input(self):
        key = self.stdscr.getch()

        if key == curses.KEY_UP:
            self.selected_difficulty -= 1
        elif key == curses.KEY_DOWN:
            self.selected_difficulty += 1

        self.selected_difficulty = max(0, min(self.selected_difficulty, 2))

        if key == 10:
            return self.selected_difficulty

        return None

    def draw_difficulty_menu(self):
        difficulties = ["EASY", "MEDIUM", "HARD"]
        self.stdscr.erase()
        self.stdscr.addstr(2, 5, 'ВЫБЕРИТЕ СЛОЖНОСТЬ', curses.color_pair(1))

        for i, item in enumerate(difficulties):
            if i == self.selected_difficulty:
                color = curses.color_pair(3)
            else:
                color = curses.color_pair(2)

            self.stdscr.addstr(3 + i, 5, item, color)

        self.stdscr.refresh()

    def draw_hud(self, player, controls, maze):
        y = len(maze.grid) + 1

        keys = ' '.join(key.upper() for key in controls.controls)

        self.stdscr.addstr(y, 0, f'{keys} — движение')
        self.stdscr.addstr(y + 1, 0, 'C — изменить управление')
        self.stdscr.addstr(y + 2, 0, f'Шагов: {player.steps}')

        self.stdscr.refresh()

    def draw_controls_menu(self, controls):
        self.stdscr.erase()

        self.stdscr.addstr(2, 5, "ИЗМЕНЕНИЕ УПРАВЛЕНИЯ",
                           curses.color_pair(1))

        self.stdscr.addstr(5, 5, "Текущие клавиши:",
                           curses.color_pair(2))


        directions = {
            (0, -1): 'Вверх',
            (0, 1): 'Вниз',
            (-1, 0): 'Влево',
            (1, 0): 'Вправо'
        }

        for i, (key, direction) in enumerate(controls.controls.items()):
            self.stdscr.addstr(
                7 + i, 5,
                f"{directions[direction]}: {key.upper()}"
            )

        self.stdscr.addstr(13, 5, "Нажмите клавишу, которую хотите заменить.")
        self.stdscr.refresh()

    def draw_control_prompt(self, message):
        self.stdscr.erase()
        self.stdscr.addstr(5, 5, message, curses.color_pair(2))
        self.stdscr.refresh()

    def draw_level_complete(self, elapsed_time, steps):
        self.stdscr.erase()

        self.stdscr.addstr(5, 5, "LEVEL COMPLETED!",
                           curses.color_pair(3))
        self.stdscr.addstr(7, 5, f"Время: {elapsed_time:.2f} сек.")
        self.stdscr.addstr(8, 5, f"Шаги: {steps}")
        self.stdscr.addstr(11, 5, "N — следующий уровень")
        self.stdscr.addstr(12, 5, "M — главное меню")

        self.stdscr.refresh()

    def draw_exit_screen(self):
        self.stdscr.erase()
        self.stdscr.addstr(2, 5, 'GAME OVER', curses.color_pair(1))
        self.stdscr.refresh()


class Game:
    def __init__(self, controls, renderer):
        self.controls = controls
        self.renderer = renderer

    def play(self, maze, player):
        start_time = time.time()
        self.renderer.draw_maze(maze, player)
        self.renderer.draw_hud(player, self.controls, maze)
        while True:
            command = self.renderer.get_key()
            if command == 'c':
                self.change_controls()
                self.renderer.draw_maze(maze, player)
                self.renderer.draw_hud(player, self.controls, maze)
                continue
            direction = self.controls.get_direction(command)

            if direction is not None:
                dx, dy = direction
                player.move(dx, dy, maze)
                self.renderer.draw_maze(maze, player)
                self.renderer.draw_hud(player, self.controls, maze)

                if player.x == maze._width - 2 and player.y == maze._height - 2:
                    elapsed_time = time.time() - start_time
                    self.renderer.draw_level_complete(elapsed_time, player.steps)
                    choice = self.renderer.get_key()

                    if choice == 'n':
                        return 'Уровень пройден!', elapsed_time, 'next'

                    elif choice == 'm':
                        return 'Уровень пройден!', elapsed_time, 'menu'

            else:
                continue

    def change_controls(self):
        self.renderer.draw_controls_menu(self.controls)
        old_key = self.renderer.get_key()

        if old_key not in self.controls.controls:
            return

        self.renderer.draw_control_prompt(
            f"Нажмите новую клавишу вместо {old_key.upper()}"
        )

        new_key = self.renderer.get_key()

        if new_key not in self.controls.controls:
            self.controls.change_key(new_key, old_key)



def main(stdscr):
    renderer = GameRenderer(stdscr)
    controls = Controls()
    game = Game(controls, renderer)

    sizes = {
        'easy': (11, 11),
        'medium': (21, 21),
        'hard': (31, 31)
    }

    completed_levels = 0
    total_steps = 0

    while True:

        while True:
            renderer.draw_main_menu(completed_levels, total_steps)
            choice = renderer.handle_menu_input()

            if choice is not None:
                break

        if choice == 0:
            while True:
                renderer.draw_difficulty_menu()
                difficulty_choise = renderer.handle_difficulty_input()

                if difficulty_choise is not None:
                    break
            difficulty_names = ['easy', 'medium', 'hard']
            difficulty_choise = difficulty_names[difficulty_choise]

            while True:
                maze = Maze(*sizes[difficulty_choise])
                maze.generate_maze()
                player = Player()


                result, elapsed_time, next_action = game.play(maze, player)

                if result == 'Уровень пройден!':
                    completed_levels += 1

                total_steps += player.steps

                if next_action == 'menu':
                    break



        elif choice == 1:
            game.change_controls()

        elif choice == 2:
            renderer.draw_exit_screen()
            renderer.get_key()
            break

if __name__ == '__main__':
    curses.wrapper(main)









