import curses

from maze import Maze
from player import Player
from controls import Controls
from renderer import GameRenderer
from game import Game


def main(stdscr):
    """
    Главная функция программы, управляющая игровым процессом.

    Создаёт необходимые объекты, отображает главное меню,
    обрабатывает выбор пользователя и запускает игру.

    Args:
        stdscr: Объект curses, представляющий окно консоли.
    """
     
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
