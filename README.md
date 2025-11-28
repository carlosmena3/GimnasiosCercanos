# Buscador de Gimnasios con Python

He creado este proyecto para aprender a conectar Python con APIs de mapas y geolocalizacion. La idea es sencilla: le das el nombre de una ciudad y el programa busca gimnasios cercanos, filtrando polideportivos u otras instalaciones que no me interesan.

## Como funciona

En lugar de usar la API de Google Maps (que requiere tarjeta de credito), he decidido utilizar **OpenStreetMap** y su API Overpass.

### Nota importante sobre los datos
Al usar una API gratuita y colaborativa, los resultados **no son perfectos**.
- La busqueda depende de lo que la gente haya etiquetado en OpenStreetMap.
- Es posible que falten gimnasios muy nuevos o que algunos nombres no sean exactos.
- Es una herramienta pensada para aprender y experimentar con datos reales, no para uso comercial critico.

## Que hace mi codigo

1. **Geolocaliza:** Convierte el nombre de la ciudad en coordenadas usando Nominatim.
2. **Busca:** Escanea un radio de 3km alrededor del centro buscando todo lo relacionado con deporte.
3. **Filtra:** He creado un algoritmo propio que elimina piscinas, pistas de futbol y polideportivos municipales para intentar mostrar solo gimnasios comerciales o boxes de entrenamiento.

## Requisitos

Necesitas tener Python instalado y la libreria `requests`.

Puedes instalarla con:
pip install -r requirements.txt

## Como usarlo

Ejecuta el archivo principal:
python main.py

Simplemente escribe el nombre de la ciudad cuando te lo pida (por ejemplo: Barcelona, Madrid, Valencia).

## Autor

https://github.com/carlosmena3