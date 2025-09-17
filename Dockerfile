# Imagen base de Python
FROM python:3.7.11-slim

# Define el directorio de trabajo dentro del contenedor
WORKDIR  /python-api

# Copia el archivo requirements al contenedor
COPY requirements.txt requirements.txt

# Instala las dependencias que hay en requirements
RUN pip install -r requirements.txt

# Copia todo el contenido del proyecto en el directorio
COPY . .

# Define el comando por defecto para ejecutar la aplicación Flask
CMD [ "python3", "-m" , "flask", "run", "--host=0.0.0.0"]
