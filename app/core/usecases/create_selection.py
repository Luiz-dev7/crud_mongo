from app.domain.entities import Selection
from app.domain.repositories import SelectionRepository
from app.domain.schemas import SelectionCreateDTO

class CreateSelectionUseCase:
    def __init__(self, repository: SelectionRepository):
        self.repository = repository
        
    async def execute(self, data: SelectionCreateDTO) -> Selection:
        selection = Selection(
            name = data.name,
            confederation = data.confederation,
            group = data.group,
            coach = data.coach,
            players = [player.model_dump() for player in data.players]     
        )
        return await self.repository.create(selection)