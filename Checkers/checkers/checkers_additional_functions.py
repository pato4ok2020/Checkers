from .constants import sizes

def get_tile_pos(pos):
    """ Перевод пиксельной позиции мыши в координаты клетки (i, j) """
    x, y = pos
    tile_w, tile_h = sizes.TILE
    i = int(x // tile_w)
    j = int(y // tile_h)
    if 0 <= i < 8 and 0 <= j < 8:
        return (i, j)
    return (-1, -1)
