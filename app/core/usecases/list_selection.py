from app.domain.entities import Selection
from app.domain.repositories import SelectionRepository

class ListSelectionUseCase:
    def __init__(self, repository: SelectionRepository):
        self.repository = repository

    async def execute(self) -> list[Selection]:
        return await self.repository.find_all()