from __future__ import annotations

from pydantic import BaseModel, Field

class PlayerDTO(BaseModel):
    name: str = Field(...,min_length = 2)
    position: str = Field(...,min_length = 2)
    age: int = Field(..., ge = 1)
    
class SelectionCreateDTO(BaseModel):
    name: str = Field(...,min_length = 2)
    confederation: str = Field(...,min_length = 2)
    group: str = Field(..., min_length = 1,max_length = 1)
    coach: str = Field(...,min_length = 2)
    players: list[PlayerDTO] = Field(default_factory = list)
    

class SelectionUpdateDTO(BaseModel):
    name: str | None = None
    confederation: str | None = None
    group: str | None = None
    coach: str | None = None
    players: list[PlayerDTO] | None = None
    
class SelectionResponseDTO(BaseModel):
    id: str | None = None
    name: str
    confederation: str
    group: str
    coach: str
    players: list[PlayerDTO]