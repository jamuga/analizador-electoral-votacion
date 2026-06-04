from fastapi import APIRouter, Request, HTTPException
import psycopg2

import os
from dotenv import load_dotenv

load_dotenv()


router = APIRouter()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

API_KEY = os.getenv("API_KEY")

def get_conn():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

@router.post("/vote")
async def vote(request: Request):

    body = await request.json()

    api_key = request.headers.get("x-api-key")
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    global_id = body.get("global_id")
    party = body.get("party")

    if not global_id or not party:
        raise HTTPException(status_code=400, detail="Missing data")

    conn = get_conn()
    cur = conn.cursor()

    # 🔥 SISTEMA FINAL: 1 persona = 1 voto actualizado (no duplicados)
    cur.execute("""
        INSERT INTO votes (global_id, party)
        VALUES (%s, %s)
        ON CONFLICT (global_id)
        DO UPDATE SET party = EXCLUDED.party
    """, (global_id, party))

    conn.commit()
    cur.close()
    conn.close()

    return {"status": "ok"}
