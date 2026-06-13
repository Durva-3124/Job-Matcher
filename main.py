from fastapi import FastAPI
app=FastAPI()
@app.get("/health")
def health_check():
    return {"satus":"healthy","message":"Durva's API is working in the backend"}