from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


items = {}
id_counter = 1

class Item(BaseModel):
    name: str
    price: float
    description: str=None


@app.post("/items/")
def create_item(item: Item):
    global id_counter
    items[id_counter] = item
    current_id = id_counter
    id_counter += 1
    return {str(current_id): item.dict()}


@app.get("/items/")
def get_items():
    return {str(item_id): item.dict() for item_id, item in items.items()}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return items[item_id].dict()


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item
    return {str(item_id): item.dict()}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"message": f"Item {item_id} deleted"}
