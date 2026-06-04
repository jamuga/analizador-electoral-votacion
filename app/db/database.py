import psycopg2
import os

DB_CONFIG = {
    "dbname": "votacion",
    "user": "votador",
    "password": "Javier774720.",
    "host": "localhost",
    "port": 5432
}

def get_conn():
    return psycopg2.connect(**DB_CONFIG)
