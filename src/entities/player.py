"""Класс игрока с базовым управлением на WASD."""

from pathlib import Path

import arcade

from src import config
from src.entities.base_entity import Entity


class Player(Entity):
    """Игровой персонаж, управляемый пользователем."""

    def __init__(
        self,
        path_or_texture: str | Path | arcade.Texture | None = None,
        scale: float = 1.0,
        center_x: float = 0.0,
        center_y: float = 0.0,
        max_hp: int = config.PLAYER_MAX_HP,
        speed: float = config.PLAYER_SPEED,
    ) -> None:
        """Создаёт игрока; при отсутствии спрайта использует квадрат-плейсхолдер."""
        if path_or_texture is None:
            path_or_texture = arcade.make_soft_square_texture(
                size=config.PLAYER_SIZE,
                color=config.PLAYER_PLACEHOLDER_COLOR,
                center_alpha=255,
                outer_alpha=255,
            )

        super().__init__(
            path_or_texture=path_or_texture,
            scale=scale,
            center_x=center_x,
            center_y=center_y,
            max_hp=max_hp,
            speed=speed,
        )
        self._pressed_keys: set[int] = set()

    def on_key_press(self, key: int) -> None:
        """Обрабатывает нажатие клавиши движения WASD."""
        if key in (arcade.key.W, arcade.key.A, arcade.key.S, arcade.key.D):
            self._pressed_keys.add(key)
            self._update_movement()

    def on_key_release(self, key: int) -> None:
        """Обрабатывает отпускание клавиши движения WASD."""
        if key in self._pressed_keys:
            self._pressed_keys.discard(key)
            self._update_movement()

    def _update_movement(self) -> None:
        """Пересчитывает направление движения игрока по зажатым клавишам."""
        dx = 0.0
        dy = 0.0

        if arcade.key.D in self._pressed_keys:
            dx += 1.0
        if arcade.key.A in self._pressed_keys:
            dx -= 1.0
        if arcade.key.W in self._pressed_keys:
            dy += 1.0
        if arcade.key.S in self._pressed_keys:
            dy -= 1.0

        self.set_movement_direction(dx, dy)
