import requests

ACCESS_KEY = "h2s6BSGs3EB3lMuk8ij7uupDTZ2UDX5u6JnSPI3Sx_M"

def obtener_imagen(query=None):
    url = "https://api.unsplash.com/photos/random"

    # Añade parámetro de búsqueda
    params = {"client_id": ACCESS_KEY}
    if query:
        params["query"] = query

    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()

        # Mostrar datos
        print("ID:", data["id"])
        print("Descripción:", data.get("description") or data.get("alt_description"))
        print("Autor:", data["user"]["name"])
        print("URL:", data["urls"]["full"])

        # Descargar imagen
        image_url = data["urls"]["full"]
        image_response = requests.get(image_url)

        if image_response.status_code == 200:
            filename = f"{data['id']}.jpg"
            with open(filename, "wb") as f:
                f.write(image_response.content)
            print(f"Imagen guardada como {filename}")
        else:
            print("Error al descargar la imagen.")
    else:
        print("Error en la petición:", response.status_code)


# Si no pasas ningún parametro, será una imagen aleatoria
print("Imagen completamente aleatoria:")
obtener_imagen()

# Si pasas parametro, será una imagen aleatoria teniendo en cuenta ese parámetro de búsqueda
print("\nImagen con búsqueda (ejemplo: 'formula1'):")
obtener_imagen("formula1")