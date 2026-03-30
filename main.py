"""
Imagina que esta API es un biblioteca de peliculas:
La función load_movies() es como un bibliotecario que carga el catálogo de 
libros (peliculas) cuando se abre la biblioteca.
La función get_movies() muestra todo el catálogo cuando alguien o pide.
La función get_movie(id) es como si alguen preguntara por un libro especifico
por su código de identificación.
La función chatbot (query) es un asistente que busca libros según palarbras clave y sinónimo.
La función get_movies_by_category (category) ayuda a encontrar peliculas según su género (acción,
comedia, etc.).

"""
# Importamos la herramientas necesarias para construir nuestra API
from fastapi import FastAPI, HTTPException # FastrAPI nos ayuda a crear la API, HTTPException manjea errores.
from fastapi.responses import HTMLResponse, JSONResponse # HTMLResponse para paginas web, JSONResponse para respuestas en formato JSON.
import pandas as pd # Pandas nos ayuda a manejar datos en tablasm como si fuera un Excel.
import nltk # NLKT es una libreria para procesar texto y analizar palabras.
from nltk.tokenize import word_tokenize # Se usa para dividir un texto en palabras individuales.
from nltk.corpus import wordnet # Nos ayuda a encontrar sinominos de palabras.

# Indicamos la ruta donde NLTK buscará los datos descargados en nuestro computador.
nltk.data.path.append('C:\\Users\\david\\AppData\\Local\\nltk_data')

# Descargamos las herramientas necesarias de NLTK para el análisis de palabras.

nltk.download('punkt') # Paquete para dividir frases en palabras.
nltk.download('wordnet') # Paquete para encontrar sinonimos de palabras en ingles.

# Función para cargar las películas desde un archivo CSV

def load_movies():
    #Leemos el archivo que contiene información de peliculas y seleccionamos las columnas mas importantes
    df = pd.read_csv("Dataset/netflix_titles.csv")[['show_id','title','release_year','listed_in','rating','description']]
    
    # Renombramos las columnas para que sean mas faciles de entender
    df.columns = ['id','title','year','category','rating','overview']
    
    #Llenamos los espacios vacios con texto vacio y comvertimos los datos en una lista de diccionarios
    return df.fillna('').to_dict(orient='records')

# Cargamos las peliculas al iniciar la API pars no leer el archivo cada vez que alguien pregunte por ellas.
movies_list = load_movies()

# Función para encontrar sinonimos de una palabra

def get_synonyms(word):
    # Usamos WordNet para obtener distintas palabras que significan lo mismo.
    return{lemma.name().lover() for syn in wordnet.synsets(word) for lemma in syn.lemmas()}

# Creamos la aplicación FastAPI, que será el motor de nuestra API
# Esto inicializa la API con un nombre y una versíon
app = FastAPI(title="Mi aplicación de Peliculas", version="1.0.0")

# Ruta de inicio: Cuando alguien entra a la API sin especificar nada, verá un mensaje de bienvenida.

@app.get('/', tags=['Home'])
def home():
# Cuando entremos al navegador a http://127.0.0.1:8000/ veremos un mensaje de bienvenida
    return HTMLResponse('<h1>Bienvenido a la API de Peliculas</h1>')

# Obteniendo la lista de peliculas
# Creamos una ruta para obtener todas las peliculas

# Ruta para obtener todas las peliculas

@app.get('/movies', tags=['Movies'])
def get_movies():
    # Si hay peliculas, las enviamos, si no, mostramos un error
    return movies_list or HTTPException(status_code=500, detail="No hay datos de peliculas disponibles")

# Ruta para obtener una ruta especifica para segun su ID
@app.get('/movies/{id}', tags=['Movies'])
def get_movie(id: str):
    # Buscamos en la lista de peliculas la que tenga el mismo ID
    return next((m for m in movies_list if m ['id'] == id), {"detalle": "pelicula no encontrada"})

# Ruta del chatbot que responde con peliculas según palabras clave de la categoria

@app.get('/chatbot', tags=['Chatbot'])
def chatbot(query: str):
    # Dividimos la consulta en palabras clave, para entender mejor la intención del usuario
    query_words =word_tokenize(query.lower())
    
    # Buscamos sinmónimos de las palabras clave para ampliar la busqueda
    synonyms = {word for q in query_words for word in get_synonyms(q)} | set(query_words)
    
    # Filtramos la lista de peliculas buscando coincidencias en la categoria
    results = [m for m in movies_list if any (s in m ['category'].lover() for s in synonyms)]
    
    # Si encontramos peliculas, enviamos una lista; si no, mostramos un mensaje de que no se encontraron coincidencias
    
    return JSONResponse (content={
        "respuesta": "Aqui tienes algunas peliculas relacionadas." if results else "No encontré peliculas en esa categoria",
        "peliculas": results
    })
    
    # Ruta para buscar peliculas por categoria especifica
    @app.get('/movies/', tags=['Movies'])
    def get_movies_by_category(category: str):
        # Filtramos la lista de peliculas según la categoría ingresada
        return [m for m in movies_list if categorylower() in m['category'].lower()]
    