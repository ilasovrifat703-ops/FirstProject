import time

from maze import Maze
from player import Player
from controls import Controls
from renderer import GameRenderer


class Game:
    """
    Класс основной логики игры.

    Отвечает за управление игровым процессом, перемещение игрока,
    проверку прохождения уровня и изменение клавиш управления.
    """

    def __init__(self, controls, renderer):
        """
        Инициализирует объект игры.

        Сохраняет объекты управления клавишами и отображения интерфейса.

        Args:
            controls (Controls): Объект, отвечающий за управление игроком.
            renderer (GameRenderer): Объект, отвечающий за отображение игры.
        """

        self.controls = controls
        self.renderer = renderer

    def play(self, maze, player):
        """
        Запускает игровой процесс на заданном уровне.

        Отображает лабиринт и игровую информацию, обрабатывает
        нажатия клавиш, перемещает игрока и проверяет достижение выхода.

        После прохождения уровня предлагает перейти к следующему
        уровню или вернуться в главное меню.

        Args:
            maze (Maze): Объект текущего лабиринта.
            player (Player): Объект игрового персонажа.

        Returns:
            tuple: Результат прохождения уровня, затраченное время
            и действие, выбранное игроком ('next' или 'menu').
        """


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

                if player.x == maze.width - 2 and player.y == maze.height - 2:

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
        """
        Изменяет клавишу управления игроком.

        Сначала отображает текущие клавиши и запрашивает клавишу,
        которую необходимо заменить. Затем предлагает ввести новую
        клавишу и обновляет настройки управления.
        """
        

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