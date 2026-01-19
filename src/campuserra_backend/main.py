# app/main.py
from fastapi import FastAPI
from campuserra_backend.db import supabase 

app = FastAPI()

@app.get("/users")
def get_users():
    response = supabase.table("Teacher").select("*").execute()
    return response.data
