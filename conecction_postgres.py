import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager

DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'proyectos',
    'user': 'postgres',
    'password': 'StrikerOne007*'
}

@contextmanager
def get_db_connection():
    conn = psycopg2.connect(**DB_CONFIG)
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

@contextmanager
def get_db_cursor(commit=True):
    with get_db_connection() as conn:
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        print("Base de datos conectada")
        try:
            yield cursor
            if commit:
                conn.commit()
        finally:
            cursor.close()