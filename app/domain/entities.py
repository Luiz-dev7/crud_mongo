from __future__ import annotations

from pydantic import BaseModel, Field

class Player(BaseModel):
    name: str = Field(...,min_length = 2)
    position: str = Field(...,min_length = 2)
    age: int = Field(..., ge = 0)
    
    
class Selection(BaseModel):
    id: str | None = None
    name: str = Field(...,min_length = 2)
    confederation: str = Field(...,min_length = 2)
    group: str = Field(...,min_length = 1,max_length = 1)
    coach: str = Field(...,min_length = 2)
    players: list[Player] = Field(default_factory = list)