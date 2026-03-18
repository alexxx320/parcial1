from pymongo import MongoClient

def get_mongo_collection():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['acortador_db']
    return db['enlaces_meta']

def guardar_enlace_mongo(enlace_id, url_imagen, descripcion):
    col = get_mongo_collection()
    col.insert_one({
        '_id': enlace_id,
        'url_imagen': url_imagen,
        'descripcion': descripcion
    })

def obtener_meta_por_id(enlace_id):
    col = get_mongo_collection()
    return col.find_one({'_id': enlace_id})

def obtener_todos_mongo():
    col = get_mongo_collection()
    return list(col.find())

def eliminar_enlace_mongo(enlace_id):
    col = get_mongo_collection()
    col.delete_one({'_id': enlace_id})
