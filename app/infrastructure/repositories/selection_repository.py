from __future__ import annotations
from typing import Any
from bson import ObjectId

from app.domain.entities import Player, Selection
from app.domain.repositories import SelectionRepository
from app.infrastructure.database import get_collection

class MongoSelectionRepository(SelectionRepository):
    
    COLLECTION_NAME = "Selecoes"
    
    @property
    def collection(self):
        return get_collection(self.COLLECTION_NAME)
    
    def _to_entity(self, data: dict[str, Any]) -> Selection:
        return Selection(
            id = str(data["_id"]),
            name = data["name"],
            confederation = data["confederation"],
            group = data["group"],
            coach = data["coach"],
            players = [Player(** player) for player in data.get("players", [])]
        )
        
    def _to_document(self, selection: Selection) -> dict[str, Any]:
        return {
            "name": selection.name,
            "confederation": selection.confederation,
            "group": selection.group,
            "coach": selection.coach,
            "players": [player.model_dump() for player in selection.players]
        }
        
    async def create(self, selection: Selection) -> Selection:
        document = self._to_document(selection)
        result = await self.collection.insert_one(document)
        document["_id"] = result.inserted_id
        return self._to_entity(document)
    
    async def find_all(self) -> list[Selection]:
        cursor = self.collection.find()
        documents =  []
        async for document in cursor:
            documents.append(self._to_entity(document))
        return documents
    
    async def find_by_id(self, selection_id: str) -> Selection:
        document = await self.collection.find_one({"_id": ObjectId(selection_id)})
        return self._to_entity(document) if document else None
    
    async def update(self, selection_id: str, data: dict[str, Any]) -> Selection | None:
        result = await self.collection.find_one_and_update(
            {"_id": ObjectId(selection_id)},
            {"$set": data},
            return_document=True,
        )
        return self._to_entity(result) if result else None
    
    async def delete(self, selection_id: str) -> bool:
        result = await self.collection.delete_one({"_id": ObjectId(selection_id)})
        return result.deleted_count == 1