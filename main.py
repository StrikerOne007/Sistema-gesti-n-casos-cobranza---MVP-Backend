from fastapi import FastAPI
from conecction_postgres import get_db_cursor

app = FastAPI()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

from pydantic import BaseModel, Field
from typing import Optional

class CrearCaso(BaseModel):
    cliente_id: int
    asesor_id: int
    descripcion: str
    estado: str = "Abierto"

        
@app.post('/registro-caso')
async def function_name(caso: CrearCaso):
    with get_db_cursor() as cursor:
        cursor.execute("""INSERT INTO casos (cliente_id, asesor_id, descripcion, estado )
                       VALUES (%s,%s,%s,%s)
                       RETURNING id;""", (caso.cliente_id, caso.asesor_id, caso.descripcion, caso.estado))
        nuevo_id = cursor.fetchone()
    return {'message': 'Created', 'id': nuevo_id['id']}

@app.get('/obtener-casos/{id_asesor}')
async def get_data(id_asesor):
    with get_db_cursor() as cursor:
        cursor.execute('SELECT * FROM casos WHERE asesor_id = %s', (id_asesor,))
        results = cursor.fetchall()
    return {'casos': results} 


@app.get('/busqueda-cliente/{id_cliente}')
async def busqueda_cliente(id_cliente):
    with get_db_cursor() as cursor:
        cursor.execute('SELECT * FROM casos WHERE cliente_id = %s ORDER BY fecha_creacion', (id_cliente,))
        casos = cursor.fetchall()
        cursor.execute('SELECT * FROM contactos_cliente WHERE cliente_id = %s', (id_cliente,))
        contactos = cursor.fetchall()
        
    return {
            'cliente_id': id_cliente,
            'casos': casos,
            'contactos': contactos
            }
    
    

@app.get('/obtener-todos-casos/')
async def obtener_todos_casos():
    with get_db_cursor() as cursor:
        cursor.execute("""SELECT c.*, a.nombre
                        FROM casos c
                        LEFT JOIN asesores a
                            ON a.id = c.asesor_id
                        ORDER BY c.fecha_creacion""")
        casos = cursor.fetchall()
    return {
            'casos': casos
            }