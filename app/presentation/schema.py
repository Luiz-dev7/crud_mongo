from pydantic import BaseModel, Field

class PlayerPayload(BaseModel):
    name: str = Field(..., min_length = 2)
    position: str = Field(..., min_length = 2)
    age: int = Field(..., ge = 1)
    
class SelectionCreateSchema(BaseModel):
    name: str = Field(..., min_length = 2)
    confederation: str = Field(..., min_length = 2)
    group: str = Field(..., min_length = 1, max_length = 1)
    coach: str = Field(..., min_length = 2)
    players: list[PlayerPayload] = Field(default_factory = list)     
    
class SelectionUpdateSchema(BaseModel):
    name: str | None = None
    confederation: str | None = None
    group: str | None = None
    coach: str | None = None
    players: list[PlayerPayload] | None = None
    
class SelectionResponsePayload(BaseModel):
   id: str | None = None
   name: str
   confederation: str
   group: str
   coach: str
   players: list[PlayerPayload]