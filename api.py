from fastapi import FastAPI, HTTPException, Response, status
from league_manager import LeagueManager
from schemas import PlayerResponse, PlayerCreate, PlayerPatch, PlayerUpdate

app = FastAPI()
manager = LeagueManager()
manager.load_players()

@app.get("/players", response_model= list[PlayerResponse])
def get_players():
    result = []

    for player in manager.players:
        result.append(player.to_dict())

    return result

@app.get("/players/{player_id}")
def get_player(player_id: int):
    player = manager.find_player_by_id(player_id)

    if player is None:
        raise HTTPException(
            status_code = 404, detail = "Player not found"
        )
    
    return player.to_dict()

@app.post(
    "/players",
    response_model=PlayerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_player(player: PlayerCreate):

    try:
        new_player = manager.create_player(
            player.name,
            player.player_id,
            player.age,
            player.team_id,
            player.position,
            player.kit_number
        )

        return new_player.to_dict()

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    
@app.delete("/players/{player_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_player(player_id: int):
    try:
        manager.delete_player(player_id)

        return Response(status_code=status.HTTP_204_NO_CONTENT)
    
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    
@app.put("/players/{player_id}", response_model=PlayerResponse)
def update_player(player_id : int, player : PlayerUpdate):
    try:
        update_player = manager.update_player_data(
            player_id,
            player.name,
            player.age,
            player.team_id,
            player.position,
            player.kit_number
        )

        return update_player.to_dict()
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )
    
@app.patch("/players/{player_id}", response_model=PlayerResponse)
def patch_player(player_id : int, player : PlayerPatch):

    try:
        updated_player = manager.patch_player_data(
            player_id,
            player.name,
            player.age,
            player.team_id,
            player.position,
            player.kit_number
        )

        return updated_player.to_dict()
    
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )