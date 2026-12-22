from pydantic import BaseModel, model_validator, Field
from .coor_package import Coor, Abs, Ord


class Config(BaseModel):
    width: int = Field(ge=1)
    height: int = Field(ge=1)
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
    n: bool
    e: bool
    s: bool
    o: bool
    x: Abs
    y: Ord
    xy: Coor
    ws: bool = False
    ft: bool = False


class Labyrinth(BaseModel):
    pass
