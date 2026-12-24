"""Абстрактный базовый класс оружия."""

from abc import ABC, abstractmethod


class Weapon(ABC):
    """Базовое оружие с параметрами урона и перезарядки."""

    def __init__(self, name: str, damage: int, cooldown: float) -> None:
        """Инициализирует параметры оружия."""
        self.name: str = name
        self.damage: int = damage
        self.cooldown: float = cooldown

    @abstractmethod
    def attack(self, *args, **kwargs) -> None:
        """Выполняет атаку оружием (переопределяется в конкретных подклассах)."""
        pass
