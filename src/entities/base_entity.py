"""Базовый класс для всех живых сущностей в игре."""

import math
from pathlib import Path

import arcade


class Entity(arcade.Sprite):
    """Базовая игровая сущность со здоровьем и скоростью перемещения."""

    def __init__(
        self,
        path_or_texture: str | Path | arcade.Texture | None = None,
        scale: float = 1.0,
        center_x: float = 0.0,
        center_y: float = 0.0,
        max_hp: int = 100,
        speed: float = 200.0,
    ) -> None:
        """Инициализирует сущность с заданными характеристиками и позицией."""
        super().__init__(
            path_or_texture=path_or_texture,
            scale=scale,
            center_x=center_x,
            center_y=center_y,
        )
        self.max_hp: int = max(1, max_hp)
        self.hp: int = self.max_hp
        self.speed: float = speed

    @property
    def is_alive(self) -> bool:
        """Возвращает True, если у сущности осталось больше 0 единиц здоровья."""
        return self.hp > 0

    def take_damage(self, amount: int) -> None:
        """Наносит урон сущности, не опуская здоровье ниже нуля."""
        if amount <= 0:
            return
        self.hp = max(0, self.hp - amount)

    def set_movement_direction(self, dx: float, dy: float) -> None:
        """Задаёт вектор скорости по направлению (dx, dy) с нормализацией диагонали."""
        length = math.hypot(dx, dy)
        if length == 0:
            self.change_x = 0.0
            self.change_y = 0.0
            return

        self.change_x = (dx / length) * self.speed
        self.change_y = (dy / length) * self.speed

    def update(self, delta_time: float = 1 / 60, *args, **kwargs) -> None:
        """Обновляет позицию сущности с учётом времени кадра (delta_time)."""
        self.center_x += self.change_x * delta_time
        self.center_y += self.change_y * delta_time
