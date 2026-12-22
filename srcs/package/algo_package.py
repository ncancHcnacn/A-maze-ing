from pydantic import BaseModel, Field
from .coor_package import Coor, Abs, Ord

class Drone(BaseModel):
    checkpoint: Coor | None = Field(default=None)   #dernier carrefour
    x: Abs
    y: Ord
    xy: Coor
    status: int  #X/NBR TILES  on peut faire un dict ici et comparer key et value

    def reset_to_checkpoint(self) -> None:
        if self.checkpoint is None:
            raise ValueError("Trying to reset on non existant checkpoint")
        self.x = checkpoint[0]
        self.y = checkpoint[1]
        self.xy = checkpoint

