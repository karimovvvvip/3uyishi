from pydantic import BaseModel

class CarCreate(BaseModel):
    name : str
    author : str
    price : int
    color : str
    year : int


class CarResponce(CarCreate):
    id: int

    class Config:
        from_attributes = True