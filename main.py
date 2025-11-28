import requests

# Configuro aqui las constantes del programa
# Uso un radio de 3km para no saturar la busqueda
RADIO_BUSQUEDA = 3000
# Es importante poner un User-Agent propio para que no me bloqueen la peticion
USER_AGENT = 'BuscadorGyms_Carlos/1.0'
TIMEOUT = 20


def obtener_coordenadas(ciudad):
    """
    Conecto con la API de Nominatim para convertir el nombre de la ciudad
    en coordenadas (latitud y longitud).
    """
    url = "https://nominatim.openstreetmap.org/search"
    headers = {'User-Agent': USER_AGENT}
    params = {'q': ciudad, 'format': 'json', 'limit': 1}

    try:
        # Hago la peticion esperando maximo 10 segundos
        r = requests.get(url, params=params, headers=headers, timeout=10)
        data = r.json()

        # Si encuentro datos, devuelvo las coordenadas
        if data:
            return data[0]['lat'], data[0]['lon']
        return None, None
    except requests.RequestException:
        return None, None


def es_gimnasio_valido(tags):
    """
    Aqui esta la logica importante. Filtro si un sitio es realmente un gimnasio
    mirando su nombre y sus etiquetas.
    """
    nombre = tags.get('name', 'Sin nombre').strip()
    tipo = tags.get('leisure', '')
    nombre_low = nombre.lower()

    # Lista de palabras que me aseguran que es un gimnasio
    palabras_clave = ["gym", "gimnasio", "fitness", "crossfit", "box", "entrenamiento", "fit", "strength"]

    # Lista de sitios que no quiero que salgan (falsos positivos)
    palabras_prohibidas = ["polideportivo", "piscina", "futbol", "soccer", "baloncesto", "padel", "tenis",
                           "club social"]

    # 1. Si el nombre tiene algo de futbol o piscina, lo descarto
    if any(p in nombre_low for p in palabras_prohibidas):
        return False

    # 2. Si la etiqueta oficial es fitness_centre, me vale
    if tipo == "fitness_centre":
        return True

    # 3. Si el nombre contiene palabras como Gym o Crossfit, tambien vale
    if any(p in nombre_low for p in palabras_clave):
        return True

    return False


def buscar_gimnasios(ciudad):
    print(f"\n--- Analizando ciudad: {ciudad} ---")

    lat, lon = obtener_coordenadas(ciudad)

    if not lat:
        print("Error: No he encontrado la ciudad. Revisa si esta bien escrita.")
        return

    print(f"Coordenadas: {lat}, {lon}")
    print(f"Descargando datos del mapa (Radio: {RADIO_BUSQUEDA / 1000} km)...")

    # Uso la API de Overpass que permite consultas complejas
    overpass_url = "http://overpass-api.de/api/interpreter"

    # Preparo la consulta buscando nodos y caminos (edificios)
    query = f"""
    [out:json][timeout:{TIMEOUT}];
    (
      node["leisure"="fitness_centre"](around:{RADIO_BUSQUEDA},{lat},{lon});
      way["leisure"="fitness_centre"](around:{RADIO_BUSQUEDA},{lat},{lon});
      node["leisure"="sports_centre"](around:{RADIO_BUSQUEDA},{lat},{lon});
      way["leisure"="sports_centre"](around:{RADIO_BUSQUEDA},{lat},{lon});
    );
    out center;
    """

    try:
        response = requests.get(overpass_url, params={'data': query}, timeout=TIMEOUT)

        if response.status_code != 200:
            print(f"Error al conectar con el servidor (Codigo {response.status_code}).")
            return

        data = response.json()
        elementos = data.get('elements', [])

        print(f"He encontrado {len(elementos)} instalaciones, ahora voy a filtrarlas...")

        resultados = []

        for sitio in elementos:
            tags = sitio.get('tags', {})

            # Uso mi funcion de filtrado para decidir si guardarlo o no
            if not es_gimnasio_valido(tags):
                continue

            # Limpio los datos para que se vean bien
            nombre = tags.get('name', 'Gimnasio sin nombre oficial').strip()
            calle = tags.get('addr:street', '')
            numero = tags.get('addr:housenumber', '')

            direccion = f"{calle} {numero}".strip()
            if not direccion:
                direccion = "Direccion no disponible"

            # Añado el gimnasio a mi lista de resultados
            resultados.append({
                "nombre": nombre,
                "direccion": direccion
            })

        if not resultados:
            print("No he encontrado gimnasios comerciales despues de filtrar.")
            return

        print(f"\nResultados: {len(resultados)} gimnasios encontrados en {ciudad}.\n")
        print("-" * 50)

        for gym in resultados:
            print(f"Nombre:    {gym['nombre']}")
            print(f"Direccion: {gym['direccion']}")
            print("-" * 50)

    except requests.exceptions.Timeout:
        print("Error: La solicitud ha tardado demasiado. Intenta reducir el radio.")
    except Exception as e:
        print(f"Error tecnico: {e}")


if __name__ == '__main__':
    while True:
        ciudad_usuario = input("\nIntroduce ciudad (o 'salir'): ")
        if ciudad_usuario.lower() == 'salir':
            break
        buscar_gimnasios(ciudad_usuario)