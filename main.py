from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
	return{"message": "Hello! This API is ruunig on my GCP VM"}
@app.get("/about")
def about():
	return{
	"name": "API",
	"version": "1.0",
	"description": "test"
}
@app.get("/calculate/{number}")
def calculate(number: int):
	return {
	"input": number,
	"doubled": number *2,
}
