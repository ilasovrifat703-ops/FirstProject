import curses

from maze import Maze
from player import Player
from controls import Controls



class GameRenderer:
    """
    Класс для отображения графического интерфейса игры в консоли.

    Отвечает за отрисовку лабиринта, главного меню, меню сложности,
    управления, игрового интерфейса и экранов завершения уровня.
    Также обрабатывает ввод клавиш в меню.
    """


    PLAYER = '\u25C9'

    def __init__(self, stdscr):
        """
        Инициализирует интерфейс игры.

        Сохраняет объект консоли, настраивает цвета и устанавливает
        начальные позиции выбранных пунктов меню.

        Args:
            stdscr: Объект curses, представляющий окно консоли.
        """

        self.stdscr = stdscr
        self.setup_colors()
        self.selected_menu_item = 0
        self.selected_difficulty = 0

    def setup_colors(self):
        """
        Настраивает цветовые пары для элементов интерфейса.

        Создаёт три цветовые пары:
        1 - голубой цвет;
        2 - жёлтый цвет;
        3 - зелёный цвет.
        """

        curses.start_color()
        curses.init_pair(1, curses.COLOR_CYAN, curses.COLOR_BLACK)
        curses.init_pair(2, curses.COLOR_YELLOW, curses.COLOR_BLACK)
        curses.init_pair(3, curses.COLOR_GREEN, curses.COLOR_BLACK)

    def draw_maze(self, maze, player):
        """
        Отображает лабиринт и текущее положение игрока.

        Стены, выход и свободные клетки отображаются разными цветами.
        После отрисовки обновляет содержимое консоли.

        Args:
            maze (Maze): Объект с данными лабиринта.
            player (Player): Объект игрового персонажа.
        """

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
        """
        Ожидает нажатия клавиши и возвращает её символ.

        Возвращает символ в нижнем регистре.

        Returns:
            str: Символ нажатой клавиши.
        """

        key = self.stdscr.getch()
        return chr(key).lower()

    def handle_menu_input(self):
        """
        Обрабатывает нажатия клавиш в главном меню.

        Стрелки вверх и вниз изменяют выбранный пункт меню.
        Enter подтверждает выбор.

        Returns:
            int: Индекс выбранного пункта меню (0, 1 или 2).
            None: Если выбор ещё не подтверждён.
        """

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
        """
        Отображает главное меню игры и статистику игрока.

        Показывает количество пройденных уровней, общее количество
        шагов и доступные пункты меню.

        Args:
            completed_levels (int): Количество пройденных уровней.
            total_steps (int): Общее количество сделанных шагов.
        """
        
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
        """
        Обрабатывает выбор уровня сложности.

        Стрелки вверх и вниз перемещают выделение между уровнями.
        Enter подтверждает выбор.

        Returns:
            int: Индекс выбранной сложности (0, 1 или 2).
            None: Если выбор ещё не подтверждён.
        """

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
        """
        Отображает меню выбора сложности игры.

        Показывает три уровня сложности: EASY, MEDIUM и HARD.
        Текущий выбранный пункт выделяется цветом.
        """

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
        """
        Отображает игровую информацию под лабиринтом.

        Показывает используемые клавиши управления, подсказку
        для изменения управления и количество сделанных шагов.

        Args:
            player (Player): Объект игрового персонажа.
            controls (Controls): Объект управления клавишами.
            maze (Maze): Объект лабиринта.
        """

        y = len(maze.grid) + 1

        keys = ' '.join(key.upper() for key in controls.controls)

        self.stdscr.addstr(y, 0, f'{keys} — движение')
        self.stdscr.addstr(y + 1, 0, 'C — изменить управление')
        self.stdscr.addstr(y + 2, 0, f'Шагов: {player.steps}')

        self.stdscr.refresh()

    def draw_controls_menu(self, controls):
        """
        Отображает меню изменения клавиш управления.

        Показывает текущие клавиши и соответствующие им направления
        движения, а также инструкцию по замене клавиши.

        Args:
            controls (Controls): Объект с текущими настройками управления.
        """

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
        """
        Отображает сообщение с инструкцией по изменению управления.

        Args:
            message (str): Текст сообщения для отображения.
        """

        self.stdscr.erase()
        self.stdscr.addstr(5, 5, message, curses.color_pair(2))
        self.stdscr.refresh()

    def draw_level_complete(self, elapsed_time, steps):
        """
        Отображает экран успешного завершения уровня.

        Показывает затраченное время, количество шагов
        и варианты дальнейших действий.

        Args:
            elapsed_time (float): Время прохождения уровня в секундах.
            steps (int): Количество сделанных шагов.
        """

        self.stdscr.erase()

        self.stdscr.addstr(5, 5, "LEVEL COMPLETED!",
                           curses.color_pair(3))
        self.stdscr.addstr(7, 5, f"Время: {elapsed_time:.2f} сек.")
        self.stdscr.addstr(8, 5, f"Шаги: {steps}")
        self.stdscr.addstr(11, 5, "N — следующий уровень")
        self.stdscr.addstr(12, 5, "M — главное меню")

        self.stdscr.refresh()

    def draw_exit_screen(self):
        """
        Отображает экран выхода из игры.

        Показывает сообщение о завершении игры.
        """
        
        self.stdscr.erase()
        self.stdscr.addstr(2, 5, 'GAME OVER', curses.color_pair(1))
        self.stdscr.refresh()