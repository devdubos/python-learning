    from contextlib import asynccontextmanager
    from uuid import UUID, uuid4
    import asyncpg
    from fastapi import APIRouter, Depends, FastAPI, HTTPException, Path, Query, status
    from fastapi.middleware.cors import CORSMiddleware
    from pydantic import BaseModel, Field


    app = FastAPI()

    items = [
        {"id": 1, "name": "Lemon tea", "category": "drinks"},
        {"id": 2, "name": "Paracetamol", "category": "meds"},
        {"id": 3, "name": "Warm blanket", "category": "home"},
    ]


    class ItemCreate(BaseModel):
        name: str
        category: str


    @app.get("/items")
    def get_items(search: str | None = None, limit: int = 10):
        result = items

        if search:
            result = [item for item in result if search.lower() in item["name"].lower()]

        return result[:limit]


    @app.post("/items", status_code=201)
    def create_item(item: ItemCreate):
        new_id = max((i["id"] for i in items), default=0) + 1
        new_item = {"id": new_id, **item.model_dump()}
        items.append(new_item)
        return new_item


    @app.delete("/items/{item_id}")
    def delete_item(item_id: int):
        for index, item in enumerate(items):
            if item["id"] == item_id:
                return items.pop(index)
        raise HTTPException(status_code=404, detail="Item not found")
