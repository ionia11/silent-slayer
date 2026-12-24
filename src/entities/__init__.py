"""Игровые сущности: базовый класс, игрок и враги."""

from src.entities.base_entity import Entity
from src.entities.enemy import Enemy
from src.entities.player import Player

__all__ = ["Entity", "Player", "Enemy"]
