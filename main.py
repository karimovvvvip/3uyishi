from fastapi import FastAPI, Depends
import uvicorn
from sqlalchemy.orm import Session


from database import Base, engine, get_db
from schemas import CarCreate, CarResponce
from models import Car

app = FastAPI()

@app.post('/cars/', response_model= CarResponce)
def add_car(car: CarCreate, db:Session = Depends(get_db)):
    db_car = Car(**car.__dict__)
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

@app.get('/cars/',response_model=list[CarResponce])
def read_cars(db: Session = Depends(get_db)):
    cars = db.query(Car).all()
    return cars

@app.post('/cars/{car_id}/', response_model=CarResponce)
def read_car(car_id:int, db: Session = Depends(get_db)):
    db_car = db.query(Car).filter(Car.id == car_id).first()
    return db_car

Base.metadata.create_all(engine)


if __name__ == '__main__':
    uvicorn.run(app)





