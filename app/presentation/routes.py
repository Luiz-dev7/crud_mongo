from fastapi import APIRouter, HTTPException, status

from app.core.usecases.create_selection import CreateSelectionUseCase
from app.core.usecases.list_selection import ListSelectionUseCase
from app.core.usecases.update_selection import UpdateSelectionUseCase
from app.core.usecases.delete_selection import DeleteSelectionUseCase
from app.core.usecases.get_selection import GetSelectionUseCase
from app.domain.schemas import SelectionCreateDTO, SelectionUpdateDTO
from app.infrastructure.repositories.selection_repository import MongoSelectionRepository
from app.presentation.schema import (
    SelectionCreateSchema,
    SelectionResponsePayload,
    SelectionUpdateSchema,
)

router = APIRouter()

repository = MongoSelectionRepository()

@router.get("/health")
async def health(): 
    return {"status": "ok"}

@router.post("/selecoes", status_code = status.HTTP_201_CREATED)
async def create_selection(payload: SelectionCreateSchema):
    use_case = CreateSelectionUseCase(repository)
    dto = SelectionCreateDTO(**payload.model_dump())
    selection = await use_case.execute(dto)
    return SelectionResponsePayload(**selection.model_dump())

@router.get("/selecoes", response_model=list[SelectionResponsePayload])
async def list_selections():
    use_case = ListSelectionUseCase(repository)
    selections = await use_case.execute()
    return [SelectionResponsePayload(**selection.model_dump()) for selection in selections]

@router.get("/selecoes/{selection_id}", response_model= SelectionResponsePayload)
async def get_selection(selection_id: str):
    use_case = GetSelectionUseCase(repository)
    selection = await use_case.execute(selection_id)
    if not selection:
        raise HTTPException(status_code = 404, detail = "Seleção não encontrada")
    return SelectionResponsePayload(**selection.model_dump())

@router.put("/selecoes/{selection_id}", response_model = SelectionResponsePayload)
async def update_selection(selection_id: str, payload: SelectionUpdateDTO):
    use_case = UpdateSelectionUseCase(repository)
    dto = SelectionUpdateDTO(**payload.model_dump(exclude_unset = True))
    selection = await use_case.execute(selection_id, dto)
    if not selection:
        raise HTTPException(status_code = 404,detail = "Seleção não encontrada")
    return SelectionResponsePayload(**selection.model_dump())

@router.delete("/selecoes/{selection_id}", status_code = status.HTTP_204_NO_CONTENT)
async def delete_selection(selection_id: str):
    use_case = DeleteSelectionUseCase(repository)
    deleted = await use_case.execute(selection_id)
    if not deleted:
        raise HTTPException(status_code = 404, detail = "Seleção não encontrada")
    return None