from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
from typing import List,Optional,Literal
import json

app=FastAPI()

class Car(BaseModel):
    id:str
    Make:str 
    Model:str 
    Year:int
    Price:float
    Engine:str
    autonomous:bool
    sold:Literal['Africa','Antartica','Asia','Europe','North America','South America']

class Car_update(BaseModel):
    Make:Optional[str] = Field(default=None)
    Model:Optional[str] =Field(default=None)
    Year:Optional[int] = Field(default=None)
    Price:Optional[float] = Field(default=None)
    Engine:Optional[str] = Field(default=None)
    autonomous:Optional[bool]= Field(default=None)
    sold:Optional[Literal['Africa','Antartica','Asia','Europe','North America','South America']]=Field(default=None)

def get_data():
    with open("database.json",'r') as R:
        return (json.load(R))
def save_data(data):
    with open("database.json",'w') as file:
        json.dump(data,file)


@app.get("/view")
async def view_data():
    return get_data()

@app.post("/create")
async def create_car(car:Car):
    data=get_data()
    if  car.id in data:
        raise HTTPException(status_code=400,detail="Already exist")
    
    data[car.id]=car.model_dump(exclude=['id'])
    save_data(data)
    return JSONResponse(status_code=201,content={"message":"car created successfully"})

@app.put("/update/{car_id}")
async def update(car_id:str,car_update:Car_update):
    data=get_data()
    if car_id not in data:
        raise HTTPException(status_code=404,detail="Data not found")
    
    existing_data=data[car_id]
    updated_data=car_update.model_dump(exclude_unset=True)
    for key,value in updated_data.items():
        existing_data[key]=value
    
    existing_data['id']=car_id

    obj=Car(**existing_data)

    data[car_id]=obj.model_dump(exclude=['id'])
    save_data(data)

    return JSONResponse(status_code=200,content="car data updated")

@app.delete("/delete/{car_id}")
def delete_car_items(car_id):
    data=get_data()
    if car_id not in data:
        raise HTTPException(status_code=404,detail="data not found")
    del data[car_id]

    save_data(data)
    return JSONResponse(status_code=200,content="Data deleted")


   



    




    

        
