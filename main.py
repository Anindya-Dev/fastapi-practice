from fastapi import FastAPI
from pydantic import BaseModel
from textblob import TextBlob
app=FastAPI()

class Item(BaseModel):
    name:str
    price:float
    is_offer:bool |None=None
@app.get("/")
def read_root():
    return {"Hello":"World"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q:str| None=None):
    return {"item_id":item_id, "q":q}
    
@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_price":item.price,"item_id":item_id}

@app.get("/greet/{name}")
def greet(name:str):
    return {"message":f"Hello {name}, welcome!"}

@app.post("/calculate")
def calculate(a:int,b:int , operation:str):
    if operation=="add":
        return {"result": a+b}
    if operation=="multiply":
        return {"result": a*b}
    else :
        return{"error":"unknown operation"}
    
@app.post("/bmi")
def bmi(weight:int,height:float):
    bmi_value=weight/(height*height)
    if bmi_value<18.5:
        category="Underweight"
    elif 18.5<=bmi_value<=24.9:
        category="Normal"
    else:
        category="Overweight"

    return {"bmi":round(bmi_value,2),"category":category}

@app.post("/sentiment")
def sentiment(text:str):
    testimonial=TextBlob(text)
    polarity=testimonial.sentiment.polarity
    if polarity > 0 :
        category="Positive"
    elif polarity==0 :
        category="Neutral" 
    else :
        category="Negative"
    return{
        "text": text ,
        "polarity":polarity,
        "sentiment": category
    }
