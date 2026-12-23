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
    grid: list[list[Tile]] = Field(default=[])
    width: int = Field(ge=2)
    height: int = Field(ge=2)

    @model_validator(mode="after")
    def gen_tiles(self) -> "Labyrinth":
        if not self.grid:
            self.grid = [[Tile(xy=(x, y)) for y in range(self.height)]
                         for x in range(self.width)]
        return self

    def gen_ft(self) -> "Labyrinth":
        if self.width >= MIN_WIDTH and self.height >= MIN_HEIGHT:
            pass
        #INIT DU GEN FT
        return self


class Drone(BaseModel):
    checkpoint: list[Coor] = Field(default=[])
    xy: Coor = (0, 0)
    status: int = 0
    cfg: Config
    lab: Labyrinth

    @model_validator(mode="after")
    def var_init(self) -> "Drone":
        self.xy = self.cfg.entry
        self.lab.grid[self.xy[0]][self.xy[1]].ws = True
        #INIT DU STATUS
        return self

    def move_back(self) -> None:
        if len(self.checkpoint) == 0:
            raise ValueError("Trying to reset on non existant checkpoint")
        wanted_tp = self.checkpoint.pop(0)
        self.xy = wanted_tp

    def add_checkpoint(self, new_checkpoint: Coor) -> None:
        self.checkpoint.insert(0, new_checkpoint)

    def move_to(self, direction: str) -> None:
        x, y = self.xy
        if direction == "n":
            if y <= 0 or self.lab.grid[x][y - 1].ft is True:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].n = False
            self.xy = (x, y - 1)
            self.lab.grid[x][y - 1].s = False
            self.lab.grid[x][y].ws = True
        elif direction == "e":
            if x >= self.cfg.width - 1 or self.lab.grid[x + 1][y] is True:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].e = False
            self.xy = (x + 1, y)
            self.lab.grid[x + 1][y].o = False
            self.lab.grid[x][y].ws = True
        elif direction == "s":
            if y >= self.cfg.height - 1 or self.lab.grid[x][y + 1] is True:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].s = False
            self.xy = (x, y + 1)
            self.lab.grid[x][y + 1].n = False
            self.lab.grid[x][y].ws = True
        elif direction == "o":
            if x <= 0 or self.lab.grid[x - 1][y] is True:
                raise ValueError("Improper drone's deplacement")
            self.lab.grid[x][y].o = False
            self.xy = (x - 1, y)
            self.lab.grid[x - 1][y].e = False
            self.lab.grid[x][y] = True
        else:
            raise ValueError("Improper direction on 'move_to'")
