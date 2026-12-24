"""Конфигурация и константы проекта Silent Slayer."""

from pathlib import Path

# Параметры окна
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_TITLE = "Silent Slayer"
BACKGROUND_COLOR = (24, 24, 36)

# Параметры тайловой карты
TILE_SIZE = 32
TILE_SCALING = 1.0

# Базовые параметры сущностей
PLAYER_MAX_HP = 100
PLAYER_SPEED = 240.0
PLAYER_SIZE = 32
PLAYER_PLACEHOLDER_COLOR = (80, 200, 120, 255)
ENEMY_PLACEHOLDER_COLOR = (220, 80, 80, 255)

# Стандартные названия слоёв карты Tiled и сцены
LAYER_FLOOR = "Floor"
LAYER_WALLS = "Walls"
LAYER_DECOR = "Decor"
LAYER_SPAWNS = "Spawns"
LAYER_PLAYER = "Player"
LAYER_ENEMIES = "Enemies"

# Типы точек спавна в объектном слое Spawns
SPAWN_PLAYER = "player"
SPAWN_ENEMY = "enemy"
SPAWN_CHEST = "chest"
SPAWN_PORTAL = "portal"

# Пути к ресурсам проекта
BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
LEVELS_DIR = ASSETS_DIR / "levels"
TILESETS_DIR = ASSETS_DIR / "tilesets"
SPRITES_DIR = ASSETS_DIR / "sprites"
PLAYER_SPRITES_DIR = SPRITES_DIR / "player"
ENEMY_SPRITES_DIR = SPRITES_DIR / "enemies"
WEAPON_SPRITES_DIR = SPRITES_DIR / "weapons"
OBJECT_SPRITES_DIR = SPRITES_DIR / "objects"
SOUNDS_DIR = ASSETS_DIR / "sounds"
UI_DIR = ASSETS_DIR / "ui"
