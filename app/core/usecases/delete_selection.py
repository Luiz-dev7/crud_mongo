from app.domain.repositories import SelectionRepository

class DeleteSelectionUseCase:
    def __init__(self, repository: SelectionRepository):
        self.repository = repository
        
    async def execute(self, selection_id: str) -> bool:
        return await self.repository.delete(selection_id)