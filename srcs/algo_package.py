from pydantic import BaseModel, Field, model_validator


class Drone(BaseModel):
    checkpoint: Coor   #dernier carrefour
    x: Abs
    y: Ord
    xy: Coor
    status: int  #X/NBR TILES
