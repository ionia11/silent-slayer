"""Загрузчик уровней из редактора Tiled (.tmx / .tmj)."""

from dataclasses import dataclass, field
from pathlib import Path

import arcade

from src import config


@dataclass
class LevelData:
    """Контейнер с загруженной сценой, картой Tiled и точками спавна."""

    scene: arcade.Scene
    tilemap: arcade.TileMap | None = None
    spawns: dict[str, list[tuple[float, float]]] = field(default_factory=dict)

    def get_player_spawn(
        self,
        default: tuple[float, float],
    ) -> tuple[float, float]:
        """Возвращает координаты спавна игрока или значение по умолчанию."""
        player_spawns = self.spawns.get(config.SPAWN_PLAYER, [])
        if player_spawns:
            return player_spawns[0]
        return default


class LevelLoader:
    """Загружает карты Tiled через arcade.load_tilemap и arcade.Scene."""

    SUPPORTED_EXTENSIONS = (".tmx", ".tmj")

    def __init__(
        self,
        levels_dir: Path = config.LEVELS_DIR,
        tile_scaling: float = config.TILE_SCALING,
    ) -> None:
        """Инициализирует загрузчик с папкой уровней и масштабом тайлов."""
        self.levels_dir: Path = levels_dir
        self.tile_scaling: float = tile_scaling

    def find_available_maps(self) -> list[Path]:
        """Возвращает отсортированный список найденных карт .tmx и .tmj."""
        if not self.levels_dir.exists():
            return []

        maps = [
            path
            for path in self.levels_dir.iterdir()
            if path.is_file() and path.suffix.lower() in self.SUPPORTED_EXTENSIONS
        ]
        return sorted(maps)

    def load_level(self, map_name: str | Path | None = None) -> LevelData:
        """Загружает указанную или первую доступную карту; без карт даёт пустую сцену."""
        map_path = self._resolve_map_path(map_name)
        if map_path is None:
            print(
                f"[LevelLoader] Карты не найдены в '{self.levels_dir}'. "
                "Запуск на пустом фоне."
            )
            return self._create_empty_level()

        layer_options = {
            config.LAYER_WALLS: {
                "use_spatial_hash": True,
            },
        }
        tilemap = arcade.load_tilemap(
            map_path,
            scaling=self.tile_scaling,
            layer_options=layer_options,
        )
        scene = arcade.Scene.from_tilemap(tilemap)
        spawns = self._extract_spawns(tilemap)
        return LevelData(scene=scene, tilemap=tilemap, spawns=spawns)

    def _resolve_map_path(self, map_name: str | Path | None) -> Path | None:
        """Находит путь к файлу карты по имени или выбирает первую доступную карту."""
        if map_name is None:
            available_maps = self.find_available_maps()
            return available_maps[0] if available_maps else None

        candidate = Path(map_name)
        if not candidate.is_absolute():
            candidate = self.levels_dir / candidate

        if candidate.is_file():
            return candidate
        return None

    def _extract_spawns(
        self,
        tilemap: arcade.TileMap,
    ) -> dict[str, list[tuple[float, float]]]:
        """Извлекает точки спавна (player, enemy, chest, portal) из слоя Spawns."""
        spawns: dict[str, list[tuple[float, float]]] = {
            config.SPAWN_PLAYER: [],
            config.SPAWN_ENEMY: [],
            config.SPAWN_CHEST: [],
            config.SPAWN_PORTAL: [],
        }

        spawn_objects = tilemap.object_lists.get(config.LAYER_SPAWNS, [])
        for obj in spawn_objects:
            spawn_kind = (obj.type or obj.name or "").strip().lower()
            point = self._extract_object_center(obj.shape)
            if point is None or not spawn_kind:
                continue
            spawns.setdefault(spawn_kind, []).append(point)

        return spawns

    @staticmethod
    def _extract_object_center(shape: object) -> tuple[float, float] | None:
        """Вычисляет центр объекта Tiled (точки или многоугольника/прямоугольника)."""
        if isinstance(shape, tuple) and len(shape) == 2:
            x, y = shape
            if isinstance(x, (int, float)) and isinstance(y, (int, float)):
                return (float(x), float(y))

        if isinstance(shape, list) and shape:
            xs = [float(point[0]) for point in shape]
            ys = [float(point[1]) for point in shape]
            return (sum(xs) / len(xs), sum(ys) / len(ys))

        return None

    @staticmethod
    def _create_empty_level() -> LevelData:
        """Создаёт пустую сцену со стандартными слоями для запуска без карты."""
        scene = arcade.Scene()
        scene.add_sprite_list(config.LAYER_FLOOR)
        scene.add_sprite_list(config.LAYER_WALLS, use_spatial_hash=True)
        scene.add_sprite_list(config.LAYER_DECOR)
        return LevelData(scene=scene, tilemap=None, spawns={})
