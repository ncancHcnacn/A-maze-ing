from typing import TypeAlias, Annotated


Abs: TypeAlias = Annotated[int, Field(ge=0)]
Ord: TypeAlias = Annotated[int, Field(ge=0)]
Coor: TypeAlias = tuple[Abs, Ord]
