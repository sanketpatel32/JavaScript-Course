# 🍃 MongoDB Integration with FastAPI (Motor)

  

FastAPI supports **MongoDB** via **Motor**, an async driver for MongoDB.  

This allows **non-blocking** database operations for high-performance apps.

  

---

  

## 🟨 Install Dependencies

```bash

pip install motor pymongo

```

  

- `motor` → async MongoDB driver.  

- `pymongo` → low-level MongoDB driver (Motor builds on it).  

  

---

  

## 🟩 Setup Database Connection

```python

from motor.motor_asyncio import AsyncIOMotorClient

  

MONGO_URL = "mongodb://localhost:27017"

client = AsyncIOMotorClient(MONGO_URL)

db = client["mydatabase"]

```

  

- `AsyncIOMotorClient` → async client for MongoDB.  

- `db` → reference to a specific database.  

  

---

  

## 🟦 Dependency Injection for DB

```python

from fastapi import Depends

  

def get_db():

    return db

  

@app.get("/items/")

async def list_items(database=Depends(get_db)):

    items = await database["items"].find().to_list(100)

    return items

```

  

➡️ Uses `Depends` for testability and modularity.  

  

---

  

## 🟪 Insert Documents

```python

@app.post("/items/")

async def create_item(item: dict, database=Depends(get_db)):

    result = await database["items"].insert_one(item)

    return {"id": str(result.inserted_id)}

```

  

➡️ MongoDB stores `_id` as `ObjectId`. Convert to `str` before returning JSON.  

  

---

  

## 🟫 Query Documents

```python

from bson import ObjectId

  

@app.get("/items/{item_id}")

async def get_item(item_id: str, database=Depends(get_db)):

    item = await database["items"].find_one({"_id": ObjectId(item_id)})

    if not item:

        return {"error": "Item not found"}

    item["_id"] = str(item["_id"])

    return item

```

  

➡️ Convert `ObjectId` → `str` for JSON response.  

  

---

  

## 🟧 Update & Delete

```python

@app.put("/items/{item_id}")

async def update_item(item_id: str, new_data: dict, database=Depends(get_db)):

    result = await database["items"].update_one({"_id": ObjectId(item_id)}, {"$set": new_data})

    return {"modified_count": result.modified_count}

  

@app.delete("/items/{item_id}")

async def delete_item(item_id: str, database=Depends(get_db)):

    result = await database["items"].delete_one({"_id": ObjectId(item_id)})

    return {"deleted_count": result.deleted_count}

```

  

---

  

## 🟨 Pydantic Models with MongoDB

Since MongoDB returns `_id` as `ObjectId`, create custom models.

  

```python

from pydantic import BaseModel, Field

from bson import ObjectId

  

class PyObjectId(ObjectId):

    @classmethod

    def __get_validators__(cls):

        yield cls.validate

  

    @classmethod

    def validate(cls, v):

        if not ObjectId.is_valid(v):

            raise ValueError("Invalid ObjectId")

        return ObjectId(v)

  

class ItemModel(BaseModel):

    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")

    name: str

    price: float

  

    class Config:

        allow_population_by_field_name = True

        arbitrary_types_allowed = True

        json_encoders = {ObjectId: str}

```

  

➡️ Handles automatic conversion of `_id` <-> `ObjectId`.  

  

---

  

## 🟦 Example Endpoint with Pydantic Model

```python

@app.post("/items/", response_model=ItemModel)

async def create_item(item: ItemModel, database=Depends(get_db)):

    item_dict = item.dict(by_alias=True)

    result = await database["items"].insert_one(item_dict)

    item_dict["_id"] = result.inserted_id

    return item_dict

```

  

---

  

## 🟪 Indexes in MongoDB

```python

@app.on_event("startup")

async def startup_event():

    await db["items"].create_index("name", unique=True)

```

  

➡️ Ensure efficient queries and enforce uniqueness.  

  

---

  

## 🎯 Summary

- Use **Motor** for async MongoDB access.  

- Always convert `_id` to string for JSON responses.  

- Use **custom Pydantic models** to handle `ObjectId`.  

- Dependency injection (`Depends`) makes testing easier.  

- Create **indexes** for performance & uniqueness.