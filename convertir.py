import json
import yaml

# Leer archivo JSON
with open("datos.json", "r") as archivo:
    datos = json.load(archivo)

# Agregar un nuevo puerto
datos["puertos"].append(4)

# Guardar JSON modificado
with open("datos_modificado.json", "w") as archivo:
    json.dump(datos, archivo, indent=4)

# Convertir a YAML
with open("datos.yaml", "w") as archivo:
    yaml.dump(datos, archivo)

print("Archivos creados correctamente")