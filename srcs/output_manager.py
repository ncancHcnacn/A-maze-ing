def tile_to_hexa(tile: Tile) -> str:
    to_convert = tile.n * 1 + tile.e * 2 + tile.s * 4 + tile.o * 8
    return format(to_convert, "X")
