from pydantic import BaseModel, Field, ConfigDict  # type: ignore[import-not-found]

class BookCreate(BaseModel):
    title: str
    author: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)

class BookResponse(BookCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)