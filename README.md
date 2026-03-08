FastAPI Practice Project 🚀

This is a practice project built using FastAPI to understand API development, request handling, JSON responses, and simple machine learning integration.

The API includes multiple endpoints demonstrating path parameters, request bodies, arithmetic logic, BMI calculation, and sentiment analysis using TextBlob.

Tech Stack

Python

FastAPI

Pydantic

TextBlob (for sentiment analysis)

Installation
1️⃣ Clone the repository
git clone <your-repo-url>
cd fastapi-practice
2️⃣ Install dependencies
pip install fastapi uvicorn textblob
3️⃣ Run the server
uvicorn main:app --reload

Server will run at:

http://127.0.0.1:8000

Interactive API docs:

http://127.0.0.1:8000/docs
API Endpoints
Root Endpoint
GET /

Response

{
  "Hello": "World"
}
Item Endpoints
Get Item
GET /items/{item_id}

Query parameter q is optional.

Example

/items/5?q=phone

Response

{
  "item_id": 5,
  "q": "phone"
}
Update Item
PUT /items/{item_id}

Request body

{
  "name": "Laptop",
  "price": 50000,
  "is_offer": true
}

Response

{
  "item_price": 50000,
  "item_id": 1
}
Greeting Endpoint
GET /greet/{name}

Example

/greet/Alex

Response

{
  "message": "Hello Alex, welcome!"
}
Calculator API
POST /calculate

Parameters

a → first number

b → second number

operation → add or multiply

Example

a=5
b=10
operation=add

Response

{
  "result": 15
}
BMI Calculator
POST /bmi

Parameters

weight (kg)

height (meters)

Example

weight=70
height=1.75

Response

{
  "bmi": 22.86,
  "category": "Normal"
}
Sentiment Analysis
POST /sentiment

Uses TextBlob to analyze text sentiment.

Example

text = "This product is amazing!"

Response

{
  "text": "This product is amazing!",
  "polarity": 0.75,
  "sentiment": "Positive"
}
Purpose of the Project

This project was created to practice:

FastAPI fundamentals

API endpoint design

Request parameters and body handling

JSON responses

Basic ML integration using TextBlob
