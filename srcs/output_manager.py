


def tile_to_hexa(tile: Tile) -> str:
    to_convert = tile.n * 1 + tile.e * 2 + tile.s * 4 + tile.o * 8
    return format(to_convert, "X")


def output_saver(lab: list[list[Tile]], cfg: Config) -> None:
    output: str = ""

    for y in range(len(lab[0])):
        for x in lab:
            output += tile_to_hexa(x[y])
        output += "\n"
    output += f"\n{cfg.entry[0]},{cfg.entry[1]}    # entry (x,y)\n"
    output += f"{cfg.exit[0]},{cfg.exit[1]}     # exit (x,y)\n"
    output += "PATH A FAIRE"
    try:
        with open(cfg.output_file, "w") as file:
            file.write(output)
    except OSError as error:
        print(f"can't write '{cfg.output_file}': {error}")
