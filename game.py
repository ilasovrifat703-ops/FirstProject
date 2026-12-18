import time

from maze import Maze
from player import Player
from controls import Controls
from renderer import GameRenderer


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