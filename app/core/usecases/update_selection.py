from typing import Any

from app.domain.entities import Selection
from app.domain.repositories import SelectionRepository
from app.domain.schemas import SelectionUpdateDTO

class UpdateSelectionUseCase:
    def __init__(self, repository: SelectionRepository):
        self.repository = repository
        
    async def execute(self, selection_id: str, data: SelectionUpdateDTO) -> Selection | None:
        payload = {
            key: value for key, value in data.model_dump(exclude_unset = True).items()
            if value is not None
        }
        return await self.repository.update(selection_id, payload)