from pydantic import BaseModel


class PlayerResponse(BaseModel):
    player_id: int
    name: str
    age: int
    team_id: int
    position: str
    kit_number: int

class PlayerCreate(BaseModel):
    player_id: int
    name: str
    age: int
    team_id: int
    position: str
    kit_number: int

class PlayerUpdate(BaseModel):
    name: str
    age: int
    team_id: int
    position: str
    kit_number: int

class PlayerPatch(BaseModel):
    name: str | None = None
    age: int | None = None
    team_id: int | None = None
    position: str | None = None
    kit_number: int | None = None