import random
import os
import msvcrt
import time


class Maze:
    def __init__(self, width, height):
        self._width = width
        self._height = height
        self.grid = [['#' for x in range(width)] for y in range(height)]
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
                if (0 < new_x < self._width - 1
                        and 0 < new_y < self._height - 1
                        and self.grid[new_y][new_x] == '#'):
                    is_found = True
                    self.grid[y + dy // 2][x + dx // 2] = ' '
                    self.grid[new_y][new_x] = ' '
                    self.stack.append((new_x, new_y))
                    break

            if not is_found:
                self.stack.pop()

        self.grid[self._height - 2][self._width - 2] = 'E'
        self.grid[1][1] = 'S'


class Player:
    def __init__(self):
        self.steps = 0
        self.x = 1
        self.y = 1

    def move(self, dx, dy, maze):
        new_x = self.x + dx
        new_y = self.y + dy

        if maze.grid[new_y][new_x] != '#':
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



class ConsoleUI:

    def print_maze(self, maze, player):
        line = ''
        for y_coord in range(len(maze.grid)):
            for x_coord in range(len(maze.grid[0])):
                if x_coord == player.x and y_coord == player.y:
                    line += 'P'
                else:
                    line += maze.grid[y_coord][x_coord]
            print(line)
            line = ''

    def clear_console(self):
        os.system('cls')

    def get_key(self):
        return msvcrt.getch().decode('utf-8').lower()

    def show_main_menu(self, completed_levels, total_steps):
        self.clear_console()

        print('╔══════════════════════════════╗')
        print('║         MAZE GAME            ║')
        print('╠══════════════════════════════╣')
        print('║          ПРОГРЕСС            ║')
        print(f'║ Пройдено уровней:{completed_levels:<10}  ║')
        print(f'║ Текущий уровень:{completed_levels + 1:<11}  ║')
        print(f'║ Всего шагов: {total_steps:<14}  ║')
        print('╠══════════════════════════════╣')
        print('║  1. Новая игра               ║')
        print('║  2. Настройки управления     ║')
        print('║  3. Выход                    ║')
        print('╚══════════════════════════════╝')

    def get_menu_choice(self):
        return input('Выберите действие: ').strip()


class Game:
    def __init__(self, controls):
        self.controls = controls
        self.ui = ConsoleUI()

    def play(self, maze, player):
        start_time = time.time()

        while True:

            keys = self.controls.controls.keys()
            print(f"Ваш ход ({' | '.join(keys).upper()})")
            command = self.ui.get_key()
            if command == 'c':
                self.change_controls()
                continue
            direction = self.controls.get_direction(command)

            if direction is not None:
                dx, dy = direction
                player.move(dx, dy, maze)
                self.ui.clear_console()
                self.ui.print_maze(maze, player)

                if player.x == maze._width - 2 and player.y == maze._height - 2:
                    elapsed_time = time.time() - start_time
                    print('Уровень пройден!')
                    print(f'Время прохождения: {elapsed_time:.2f} сек.')

                    time.sleep(3)
                    return 'Уровень пройден!', elapsed_time


            else:
                print('Неизвестная команда.')

    def change_controls(self):
        print('Какую клавишу хотите заменить?')
        old_key = input().lower()


        print('На какую клавишу хотите заменить?')
        new_key = input().lower()

        if (old_key in self.controls.controls
                and new_key not in self.controls.controls
                and new_key != 'c'):
            self.controls.change_key(new_key, old_key)
            print(f'Клавиша {old_key.upper()} заменена на {new_key.upper()}')
        else:
            print('Невозможно изменить управление. Проверьте клавиши.')


if __name__ == '__main__':
    controls = Controls()
    game = Game(controls)
    ui = ConsoleUI()

    sizes = {
        'easy': (11, 11),
        'medium': (21, 21),
        'hard': (31, 31)
    }
    completed_levels = 0
    total_steps = 0

    while True:
        ui.show_main_menu(completed_levels, total_steps)
        choice = ui.get_menu_choice()

        if choice == '1':
            users_choose = input(
                'Выберите сложность: easy / medium / hard: '
            ).lower()

            while users_choose not in sizes:
                print('Неверный ввод!')
                users_choose = input(
                    'Выберите сложность: easy / medium / hard: '
                ).lower()

            maze = Maze(*sizes[users_choose])
            maze.generate_maze()

            player = Player()
            ui.print_maze(maze, player)

            result, elapsed_time = game.play(maze, player)
            print(result)
            print(f'Время прохождения: {elapsed_time:.2f} сек.')

            if result == 'Уровень пройден!':
                completed_levels += 1

            total_steps += player.steps

        elif choice == '2':
            game.change_controls()
            input('Нажмите Enter, чтобы вернуться в меню...')

        elif choice == '3':
            print('До встречи!')
            break

        else:
            print('Неизвестная команда!')
            input('Нажмите Enter, чтобы продолжить...')







