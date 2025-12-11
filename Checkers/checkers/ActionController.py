import pygame
from .checkers_additional_functions import get_tile_pos
from .constants import teams, colors, sizes
from .Tiles import Tiles
from .Pieces import Pieces

class ActionController:
    """
    Контроллер действий игры

    Отвечает за:
    - выбор и перемещение фигур
    - проверку правил (взятия, серии, победа)
    - обработку событий мыши и клавиатуры
    - хранение состояния игры (выбранная фигура, команда)
    """
    def __init__(self, game_surface, Tiles: Tiles, pieces: Pieces):
        self.__game_surface = game_surface
        self.__Tiles = Tiles
        self.__pieces = pieces
        self.__next_team = teams.WHITE
        self.__selected_piece = None 
        self.__game_over = False
        self.__winner_text = None

    def draw(self):
        """ Отрисовка доски, фигур и текста победителя (если игра закончена) """
        self.__Tiles.draw()
        self.__pieces.draw()

        if self.__game_over and self.__winner_text:
            font_big = pygame.font.SysFont(None, 48)
            img = font_big.render(self.__winner_text, True, colors.TEXT)
            self.__game_surface.blit(img, (
                (sizes.SCREEN[0] - img.get_width()) / 2, (sizes.SCREEN[1] - img.get_height()) // 2
                ))

    def __end_game(self, winner_name: str):
        """ Устанавливает состояние конца игры и текст победителя """
        self.__game_over = True
        self.__winner_text = winner_name + " победили!"

    def __mouse_button_down(self, pos):
        """ Обработка клика мыши по доске """
        if self.__game_over or pos == (-1, -1):
            return

        clicked_piece = self.__pieces.get_piece(pos)

        if clicked_piece and clicked_piece.get_team() == self.__next_team:
            if self.__pieces.team_has_captures(self.__next_team):
                if not self.__pieces.piece_has_captures(clicked_piece):
                    return

            moves = self.__pieces.active_piece(clicked_piece)
            self.__Tiles.tile_set_active(pos, moves)
            self.__selected_piece = clicked_piece
            return

        if self.__selected_piece:
            moves_map = getattr(self.__pieces, "_last_moves_map", {})

            if pos in moves_map:
                piece_before = self.__selected_piece
                was_capture = self.__pieces.move_piece_by(self.__selected_piece, pos)

                opponent = teams.WHITE if self.__next_team == teams.BLACK else teams.BLACK

                if self.__pieces.count_team(opponent) == 0:
                    winner = "Белые" if self.__next_team == teams.WHITE else "Чёрные"
                    self.__end_game(winner)
                    return

                if was_capture:
                    continued_map = getattr(self.__pieces, "_last_moves_map", {})
                    if continued_map:
                        self.__selected_piece = piece_before
                        self.__Tiles.tile_set_active(piece_before.get_pos(), list(continued_map.keys()))
                        return
                    else:
                        self.__selected_piece = None
                        self.__Tiles.clear()
                        self.__next_team = opponent
                else:
                    self.__selected_piece = None
                    self.__Tiles.clear()
                    self.__next_team = opponent

                if self.__pieces.count_team(self.__next_team) == 0 or not self.__pieces.exists_moves(self.__next_team):
                    winner = "Белые" if self.__next_team == teams.BLACK else "Чёрные"
                    self.__end_game(winner)
                    return
            else:
                self.__selected_piece = None
                self.__Tiles.clear()

    def restart(self):
        """ Сброс игры к начальному состоянию """
        self.__game_surface = pygame.Surface(sizes.GAME_SURFACE)
        self.__Tiles = Tiles(self.__game_surface)
        self.__pieces = Pieces(self.__game_surface)
        self.__next_team = teams.WHITE
        self.__selected_piece = None
        self.__game_over = False
        self.__winner_text = None

    def give_event(self, event: pygame.event.Event):
        """ Передача события контроллеру """
        if self.__game_over:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                self.restart()
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = get_tile_pos(pygame.mouse.get_pos())
            self.__mouse_button_down(pos)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            self.restart()
