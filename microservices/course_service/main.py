from fastapi import FastAPI
app=FastAPI()

courses=[
    {"id":1,"name":"Math"},
    {"id":2,"name":"Science"}
]

@app.get("/courses")
def get_courses():
    return {"courses": courses}