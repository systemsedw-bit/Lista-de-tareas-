# Dockerfile — Lista de Tareas
# Asignatura: Construcción de Software (ASUC00947)
# Universidad Continental

# Imagen base oficial de Python (versión slim para reducir tamaño)
FROM python:3.11-slim

# Metadatos del contenedor
LABEL maintainer="Equipo de Construcción de Software"
LABEL version="1.0"
LABEL description="Aplicación web Lista de Tareas - ASUC00947"

# Establecer directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar archivo de dependencias primero (aprovecha caché de Docker)
COPY requirements.txt .

# Instalar dependencias del proyecto
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el código de la aplicación
COPY app/ ./app/
COPY tests/ ./tests/

# Variable de entorno para Flask
ENV FLASK_APP=app/app.py
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# Exponer el puerto de la aplicación
EXPOSE 5000

# Comando para iniciar la aplicación
CMD ["python", "app/app.py"]
