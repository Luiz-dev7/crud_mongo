from app.domain.entities import Selection
from app.domain.repositories import SelectionRepository

class GetSelectionUseCase:
    def __init__(self, repository: SelectionRepository):
        self.repository = repository

    async def execute(self, selection_id: str) -> Selection | None:
        return await self.repository.find_by_id(selection_id)


