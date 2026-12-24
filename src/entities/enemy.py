"""Базовый класс врагов для дальнейшего наследования мобов и боссов."""

from pathlib import Path

import arcade

from src import config
from src.entities.base_entity import Entity


class Enemy(Entity):
    """Базовый враг с параметрами урона, радиуса обнаружения и заготовкой ИИ."""

    def __init__(
        self,
        path_or_texture: str | Path | arcade.Texture | None = None,
        scale: float = 1.0,
        center_x: float = 0.0,
        center_y: float = 0.0,
        max_hp: int = 50,
        speed: float = 120.0,
        damage: int = 10,
        detection_radius: float = 250.0,
    ) -> None:
        """Инициализирует врага; при отсутствии спрайта создаёт квадрат-плейсхолдер."""
        if path_or_texture is None:
            path_or_texture = arcade.make_soft_square_texture(
                size=config.PLAYER_SIZE,
                color=config.ENEMY_PLACEHOLDER_COLOR,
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
        self.damage: int = damage
        self.detection_radius: float = detection_radius

    def update_ai(self, target: Entity, delta_time: float) -> None:
        """Обновляет поведение врага относительно цели (заглушка для подклассов)."""
        pass
