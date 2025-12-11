import pygame
from .constants import sizes, colors, tile_statuses

class Tile:
    """
    Класс отдельной клетки доски

    Отвечает за:
    - статус
    - отрисовку на поверхности
    """
    def __init__(self, i, j, surface):
        self.__i = i
        self.__j = j
        self.__surface = surface
        self.__status = None
        self.set_default()

    def __draw_point_to_move(self):
        """ Отрисовка индикатора возможного хода """
        color = colors.POINT_TO_MOVE
        ellipse_width, ellipse_height = sizes.POINT_TO_MOVE
        tile_width, tile_height = sizes.TILE
        ellipse_coord_x = self.__i * tile_width + tile_width / 2 - ellipse_width / 2
        ellipse_coord_y = self.__j * tile_height + tile_height / 2 - ellipse_height / 2
        rect = (ellipse_coord_x, ellipse_coord_y, ellipse_width, ellipse_height)
        pygame.draw.ellipse(self.__surface, color, rect)

    def set_default(self):
        """ Установка стандартного статуса клетки """
        self.__status = tile_statuses.DEFAULT

    def set_point_to_move(self):
        """ Установка статуса точки возможного хода """
        self.__status = tile_statuses.POINT_TO_MOVE

    def set_active(self):
        """ Установка активного статуса """
        self.__status = tile_statuses.ACTIVE

    def set_status(self, status):
        """ Установка конкретного статуса клетки """
        self.__status = status

    def draw(self):
        """ Отрисовка клетки на доске """
        tile_w, tile_h = sizes.TILE
        color = colors.TILE_WHITE if (self.__i + self.__j) % 2 == 0 else colors.TILE_GREEN
        if self.__status == tile_statuses.ACTIVE:
            color = colors.ACTIVE
        rect = (self.__i * tile_w, self.__j * tile_h, tile_w, tile_h)
        pygame.draw.rect(self.__surface, color, rect)
        if self.__status == tile_statuses.POINT_TO_MOVE:
            self.__draw_point_to_move()
