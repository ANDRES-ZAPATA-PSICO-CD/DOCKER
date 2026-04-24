# Imagen base con Python
FROM python:3.11-slim

# Carpeta de trabajo
WORKDIR /app

# Copiar todo al contenedor
COPY . .

# Instalar las librerías
RUN pip install pandas matplotlib 

# Ejecutar el script
CMD ["python", "analisis.py"]