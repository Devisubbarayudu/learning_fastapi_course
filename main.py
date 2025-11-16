from fastapi import FastAPI, HTTPException
from models import Item

app = FastAPI()

items_db: list[Item] = []

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI!"}

@app.get("/items")
def get_items():
    return items_db

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="not found")

@app.post("/items")
def create_item(item: Item):
    for existing in items_db:
        if existing.id == item.id:
            raise HTTPException(status_code=400, detail="already exists")
    items_db.append(item)
    return {"message": "Item added", "item": item}

@app.put("/items/{item_id}")
def update_item(item_id: int, updated_item: Item):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db[index] = updated_item
            return {"message": "Item updated", "item": updated_item}
    raise HTTPException(status_code=404, detail="not found")

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            del items_db[index]
            return {"message": "Item deleted"}
    raise HTTPException(status_code=404, detail="not found")












# from fastapi import FastAPI
# from models_fixed import Item

# app = FastAPI()


# @app.get("/")
# def read_root():
# 	return {"status": "ok"}


# @app.post("/items/")
# def create_item(item: Item):
# 	return item

