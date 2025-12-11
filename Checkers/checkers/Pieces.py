import pygame
from .Piece import Piece
from .constants import teams, piece_statuses

class Pieces:
    """
    Класс управления всеми фигурами на доске.

    Отвечает за:
    - поиск возможных ходов и взятий
    - выполнение перемещений
    - удаление фигур
    - проверку конца игры
    """

    def __init__(self, surface):
        self.__pieces = pygame.sprite.Group()
        self.__surface = surface
        self._last_moves_map = {}

        for col in range(8):
            for row in range(8):
                if (col + row) % 2 == 1:
                    team = None
                    if row >= 5:
                        team = teams.WHITE
                    elif row <= 2:
                        team = teams.BLACK

                    if team:
                        self.__pieces.add(Piece(col, row, team))

    def get_piece(self, position):
        """ Получить фигуру по координатам """
        for p in self.__pieces:
            if p.get_pos() == position:
                return p
        return None

    def remove_piece(self, position):
        """ Удалить фигуру с доски """
        for p in list(self.__pieces):
            if p.get_pos() == position:
                self.__pieces.remove(p)
                return

    def __is_occupied(self, pos, visited, positions_map):
        """ Проверяет, занята ли клетка фигурами, с учётом уже посещённых """
        return pos in positions_map and pos not in visited

    def __dfs_attack(self, pos, captured, visited, team, positions_map, captures):
        """z
        Рекурсивный поиск возможных взятий для шашки.
        pos: текущая позиция
        captured: список съеденных координат
        visited: множество уже посещённых позиций
        team: команда фигуры
        positions_map: словарь {позиция: фигура}
        captures: словарь конечных клеток и съеденных
        """
        directions = [(-1,-1), (-1,1), (1,-1), (1,1)]
        x, y = pos
        found = False

        for dx, dy in directions:
            mid = (x + dx, y + dy)
            land = (x + 2*dx, y + 2*dy)

            if not (0 <= land[0] < 8 and 0 <= land[1] < 8):
                continue

            mid_piece = positions_map.get(mid)

            if mid_piece and mid_piece.get_team() != team and mid not in visited \
               and not self.__is_occupied(land, visited, positions_map):

                new_cap = captured + [mid]
                new_vis = visited | {mid}
                found = True
                self.__dfs_attack(land, new_cap, new_vis, team, positions_map, captures)

        if not found and captured:
            captures[pos] = captured

    def __search_captures_for_piece(self, piece):
        """
        Возвращает возможные взятия для фигуры.
        Выбирает алгоритм поиска в зависимости от типа фигуры.
        piece: объект Piece
        return: словарь {конечная_клетка: [список_съеденных координат]}
        """
        positions_map = {p.get_pos(): p for p in self.__pieces if p is not piece}
        captures = {}
        start_pos = piece.get_pos()
        team = piece.get_team()

        self.__dfs_attack(start_pos, [], set(), team, positions_map, captures)

        return captures

    def active_piece(self, piece, simulate=False):
        """
        Возвращает доступные ходы или взятия для выбранной фигуры.
        piece: объект Piece
        simulate: если True, не обновляет _last_moves_map
        return: список возможных конечных позиций
        """
        captures = self.__search_captures_for_piece(piece)
        if captures:
            if not simulate:
                self._last_moves_map = captures
            return list(captures.keys())

        positions_map = {p.get_pos(): p for p in self.__pieces}
        moves = []
        col, row = piece.get_pos()
        directions = [(-1,-1), (-1,1), (1,-1), (1,1)]

        if piece.get_status() == piece_statuses.MAN:
            step = -1 if piece.get_team() == teams.WHITE else 1
            for dx in [-1, 1]:
                new_pos = (col + dx, row + step)
                if 0 <= new_pos[0] < 8 and 0 <= new_pos[1] < 8:
                    if new_pos not in positions_map:
                        moves.append(new_pos)
        else:
            for dx, dy in directions:
                new_pos = (col + dx, row + dy)
                if 0 <= new_pos[0] < 8 and 0 <= new_pos[1] < 8 and new_pos not in positions_map:
                    moves.append(new_pos)

        if not simulate:
            self._last_moves_map = {m: [] for m in moves}

        return moves

    def team_has_captures(self, team):
        """
        Проверяет, есть ли у команды фигуры, которые могут взять соперника.
        team: команда
        return: True/False
        """
        for p in self.__pieces:
            if p.get_team() == team:
                if self.__search_captures_for_piece(p):
                    return True
        return False

    def piece_has_captures(self, piece):
        """ Проверяет, может ли фигура взять соперника """
        return bool(self.__search_captures_for_piece(piece))

    def exists_moves(self, team):
        """ Проверяет, есть ли у команды доступные ходы """
        for p in self.__pieces:
            if p.get_team() == team and self.active_piece(p, simulate=True):
                return True
        return False

    def count_team(self, team):
        """ Возвращает количество фигур указанной команды """
        return sum(1 for p in self.__pieces if p.get_team() == team)

    def move_piece_by(self, piece, end_pos):
        """
        Переместить фигуру с учётом взятий
        вернет True, если были взятия (возможное продолжение), иначе False
        """
        dest = tuple(end_pos)
        captured_positions = list(self._last_moves_map.get(dest, []))

        for cap in captured_positions:
            self.remove_piece(cap)

        piece.change_pos(dest[0], dest[1])

        if piece.get_team() == teams.BLACK and dest[1] == 7:
            piece.make_king()
        if piece.get_team() == teams.WHITE and dest[1] == 0:
            piece.make_king()

        if captured_positions:
            cont = self.__search_captures_for_piece(piece)
            self._last_moves_map = cont if cont else {}
            return True

        self._last_moves_map = {}
        return False

    def draw(self):
        """ Обновление состояния всех фигур и отрисовка на поверхности """
        for p in self.__pieces:
            p.update()
        self.__pieces.draw(self.__surface)
