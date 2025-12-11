from .Tile import Tile

class Tiles:
    """
    Класс всех клеток доски

    Отвечает за:
    - отрисовку доски
    """
    def __init__(self, surface):
        self.__tiles = [[Tile(i, j, surface) for j in range(8)] for i in range(8)]

    def clear(self):
        """ Сброс всех клеток в дефолтное состояние """
        for column in self.__tiles:
            for tile in column:
                tile.set_default()

    def __active_points(self, points_to_move):
        """ Подсветка возможных точек хода """
        if points_to_move:
            for (i, j) in points_to_move:
                if 0 <= i < 8 and 0 <= j < 8:
                    self.__tiles[i][j].set_point_to_move()

    def tile_set_active(self, pos, points_to_move=None):
        """ Выделение выбранной клетки и подсветка возможных ходов """
        i, j = pos
        self.clear()
        if 0 <= i < 8 and 0 <= j < 8:
            self.__tiles[i][j].set_active()
        self.__active_points(points_to_move)

    def draw(self):
        """ Отрисовка всех клеток доски """
        for col in self.__tiles:
            for tile in col:
                tile.draw()
