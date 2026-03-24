from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

class EnlaceMongo:

    def __init__(self):
        self.uri     = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
        self.db_name = os.getenv('MONGO_DATABASE', 'acortador_db')

    def get_collection(self):
        client = MongoClient(self.uri)
        db = client[self.db_name]
        return db['enlaces_meta']

    def guardar(self, enlace_id, url_imagen, descripcion):
        col = self.get_collection()
        col.insert_one({
            '_id':         enlace_id,
            'url_imagen':  url_imagen,
            'descripcion': descripcion
        })

    def obtener_por_id(self, enlace_id):
        col = self.get_collection()
        return col.find_one({'_id': enlace_id})

    def obtener_todos(self):
        col = self.get_collection()
        return list(col.find())

    def eliminar(self, enlace_id):
        col = self.get_collection()
        col.delete_one({'_id': enlace_id})
