"""Data models used to build a Labyrinth"""

from typing import TypeAlias, Annotated
from pydantic import Field, BaseModel, model_validator


Abs: TypeAlias = Annotated[int, Field(ge=0)]
Ord: TypeAlias = Annotated[int, Field(ge=0)]
Coor: TypeAlias = tuple[Abs, Ord]


class Config(BaseModel):
    width: int = Field(ge=2)
    height: int = Field(ge=2)
    entry: Coor
    exit: Coor
    output_file: str = Field(default="maze.txt")
    perfect: bool
    ft_flag: bool = Field(default=True)

    @model_validator(mode="after")
    def extra_rules(self) -> "Config":
        if self.entry[0] >= self.width:
            raise ValueError("error entry[x] >= width")
        if self.entry[1] >= self.height:
            raise ValueError("error entry[y] >= height")
        if self.exit[0] >= self.width:
            raise ValueError("error exit[x] >= width")
        if self.exit[1] >= self.height:
            raise ValueError("error exit[y] >= height")
        if self.entry == self.exit:
            raise ValueError("entry and exit coors are the same")
        return self


class Tile(BaseModel):
    n: bool = Field(default=True)
    e: bool = Field(default=True)
    s: bool = Field(default=True)
    o: bool = Field(default=True)
    xy: Coor
    ws: bool = Field(default=False)
    ft: bool = Field(default=False)

    def set_ft(self) -> None:
        self.ft = True
        self.n = True
        self.e = True
        self.s = True
        self.o = True
        self.ws = True


class Labyrinth(BaseModel):
    cfg: Config
    grid: list[list[Tile]] = Field(default=[])

    @model_validator(mode="after")
    def gen_tiles(self) -> "Labyrinth":
        if not self.grid:
            self.grid = [[Tile(xy=(x, y)) for y in range(self.cfg.height)]
                         for x in range(self.cfg.width)]
        return self

    @model_validator(mode="after")
    def gen_ft(self) -> "Labyrinth":
        if not self.cfg.ft_flag:
            return self
        if self.cfg.width < 9 or self.cfg.height < 7:
            print("Error: maze too small for the 42 pattern")
            return self
        off_x = (self.cfg.width - 7) // 2
        off_y = (self.cfg.height - 5) // 2
        for dy, row in enumerate(("#...###",
                                  "#.....#",
                                  "###.###",
                                  "..#.#..",
                                  "..#.###")):
            for dx, char in enumerate(row):
                if char == "#":
                    self.grid[off_x + dx][off_y + dy].set_ft()
        for x, y in (self.cfg.entry, self.cfg.exit):
            if self.grid[x][y].ft:
                raise ValueError("entry or exit is inside the 42 pattern")
        return self


class Drone(BaseModel):
    checkpoint: list[Coor] = Field(default=[])
    xy: Coor = (0, 0)
    status: int = 0
    lab: Labyrinth

    @model_validator(mode="after")
    def var_init(self) -> "Drone":
        self.xy = self.lab.cfg.entry
        x, y = self.xy
        self.lab.grid[x][y].ws = True
        self.status = 1
        cfg = self.lab.cfg
        if (cfg.ft_flag is True and cfg.width >= 9 and cfg.height >= 7):
            self.status += 18
        return self

    def move_back(self) -> None:
        if len(self.checkpoint) == 0:
            raise ValueError("Trying to reset on non existant checkpoint")
        self.xy = self.checkpoint.pop(0)

    def add_checkpoint(self, new_checkpoint: Coor) -> None:
        self.checkpoint.insert(0, new_checkpoint)

    def move_to(self, direction: str) -> None:
        x, y = self.xy
        if direction == "n":
            if y <= 0 or self.lab.grid[x][y - 1].ft:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].n = False
            self.xy = (x, y - 1)
            self.lab.grid[x][y - 1].s = False
        elif direction == "e":
            if x >= self.lab.cfg.width - 1 or self.lab.grid[x + 1][y].ft:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].e = False
            self.xy = (x + 1, y)
            self.lab.grid[x + 1][y].o = False
        elif direction == "s":
            if y >= self.lab.cfg.height - 1 or self.lab.grid[x][y + 1].ft:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].s = False
            self.xy = (x, y + 1)
            self.lab.grid[x][y + 1].n = False
        elif direction == "o":
            if x <= 0 or self.lab.grid[x - 1][y].ft:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].o = False
            self.xy = (x - 1, y)
            self.lab.grid[x - 1][y].e = False
        else:
            raise ValueError("Improper direction on 'move_to'")
        x, y = self.xy
        if self.lab.grid[x][y].ws is False:
            self.lab.grid[x][y].ws = True
            self.status += 1
