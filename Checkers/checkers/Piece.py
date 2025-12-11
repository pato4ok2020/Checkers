import pygame
from .constants import sizes, teams, piece_statuses, colors, icons

class Piece(pygame.sprite.Sprite):
    """
    Класс одной фигуры на игровом поле

    Отвечает за:
    - автоматическое превращение в дамку
    - визуальное отображение
    - изменение позиции фигуры на доске
    """
    def __init__(self, i, j, team):
        super().__init__()
        self.__i = i
        self.__j = j
        self.__team = team
        self.__status = piece_statuses.MAN
        self.__color = colors.PIECE_BLACK if team == teams.BLACK else colors.PIECE_WHITE

        width, height = sizes.PIECE
        self.image = pygame.Surface((int(width), int(height)), pygame.SRCALPHA)
        self.rect = self.image.get_rect()

    def __draw_piece(self):
        """ Перерисовывает изображение фигуры """
        i = self.__i
        j = self.__j
        self.image.fill((0, 0, 0, 0))
        tile_w, tile_h = sizes.TILE
        self.rect.center = (int(i * tile_w + tile_w / 2), int(j * tile_h + tile_h / 2))

        pygame.draw.ellipse(self.image, self.__color, self.image.get_rect())

        if self.__status == piece_statuses.KING:
            crown_img = icons.WHITE_CROWN if self.__team == teams.WHITE else icons.BLACK_CROWN
            if crown_img:
                crown = pygame.transform.scale(crown_img, (int(sizes.CROWN[0]), int(sizes.CROWN[1])))
                cx = (self.image.get_width() - crown.get_width()) // 2
                cy = (self.image.get_height() - crown.get_height()) // 2
                self.image.blit(crown, (cx, cy))

    def change_pos(self, i, j):
        """ Изменяет координаты фигуры на доске и перерисовывает её на новом месте """
        self.__i = i
        self.__j = j

    def get_pos(self):
        """ Возвращает текущие координаты шашки (i, j) """
        return (self.__i, self.__j)

    def get_team(self):
        """ Возвращает команду фигуры """
        return self.__team

    def get_status(self):
        """ Возвращает статус фигуры """
        return self.__status

    def make_king(self):
        """ Превращает шашку в дамку """
        self.__status = piece_statuses.KING

    def update(self):
        """ Обновляет состояние фигуры """
        j = self.__j

        if self.__team == teams.BLACK and j == 7:
            self.__status = piece_statuses.KING
        elif self.__team == teams.WHITE and j == 0:
            self.__status = piece_statuses.KING

        self.__draw_piece()