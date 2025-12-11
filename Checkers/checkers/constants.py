import os
from pygame import image

class sizes:
    """ Размеры """
    SCREEN = (736, 736)
    GAME_SURFACE = (736, 736)
    TILE = (SCREEN[0] // 8, SCREEN[1] // 8)
    POINT_TO_MOVE = (TILE[0] // 3, TILE[1] // 3)
    PIECE = (int(TILE[0] / 1.5), int(TILE[1] / 1.5))
    CROWN = POINT_TO_MOVE

class coordinates:
    """ Координаты """
    GAME_SURFACE = (0, 0)

class colors:
    """ Цвета """
    TILE_GREEN = (115, 149, 82)
    TILE_WHITE = (235, 236, 208)
    PIECE_BLACK = (92, 89, 87)
    PIECE_WHITE = (255, 255, 255)
    POINT_TO_MOVE = (212, 212, 212)
    ACTIVE = (255, 250, 117)
    HIGHLIGHT_BORDER = (50, 120, 255)
    TEXT = (20, 20, 20)

class teams:
    """ Команды """
    WHITE = 1
    BLACK = 2

class tile_statuses:
    """ Статусы клеток """
    DEFAULT = 1 
    ACTIVE = 2
    POINT_TO_MOVE = 3

class piece_statuses:
    """ Статусы шашек """
    MAN = 1
    KING = 2

class icons:
    """ Иконки корон для дамок """
    base = os.path.dirname(__file__)
    WHITE_CROWN = image.load(os.path.join(base, "icons", "white_crown.png"))
    BLACK_CROWN = image.load(os.path.join(base, "icons", "black_crown.png"))