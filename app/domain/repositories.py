from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any

from app.domain.entities import Selection

class SelectionRepository(ABC):
    
    @abstractmethod
    async def create(self, selection: Selection) -> Selection:
        """ Cria uma seleção no repositório e retorna a seleção criada. """
        raise NotImplementedError
    
    @abstractmethod
    async def find_all(self) -> list[Selection]:
        """ Retorna todas as seleções"""
        raise NotImplementedError
    
    @abstractmethod
    async def find_by_id(self, selection_id: str) -> Selection:
        """ Buscar uma seleção pelo seu ID e retornar a seleção"""
        raise NotImplementedError
    
    @abstractmethod
    async def update(self, selection_id: str, data: dict[str, Any]) -> Selection | None: 
        """ Atualiza os campos de uma seleção e retorna a seleção atualizada"""
        raise NotImplementedError
    
    @abstractmethod
    async def delete(self, selection_id: str) -> bool:
        """ Deleta uma seleção pelo seu ID e retorna true se a exclusão foi bem-sucedida"""
        raise NotImplementedError