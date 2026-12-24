"""Точка входа для запуска игры Silent Slayer."""

import arcade

from src.game import GameWindow


def main() -> None:
    """Создаёт окно игры, инициализирует сцену и запускает игровой цикл."""
    window = GameWindow()
    window.setup()
    arcade.run()


if __name__ == "__main__":
    main()
