from pydantic import BaseModel, Field, model_validator
from .coor_package import Coor, Abs, Ord

class Drone(BaseModel):
    checkpoint: Coor   #dernier carrefour
    x: Abs
    y: Ord
    xy: Coor
    status: int  #X/NBR TILES  on peut faire un dict ici et comparer key et value

    def reset_to_checkpoint(self) -> None:
        if not checkpoint:
            raise ValueError("Trying to reset on non existant checkpoint")
        self.x = checkpoint[0]
        self.y = checkpoint[1]
        self.xy = checkpoint
        return

