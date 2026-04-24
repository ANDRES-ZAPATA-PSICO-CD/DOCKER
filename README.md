# Análisis de Netflix con Docker - Equipo 8

Mini proyecto que analiza el catálogo de Netflix usando Python y lo ejecuta dentro de un contenedor Docker.

## Integrantes

Andres Zapata y JUAN PABLO PEREZ HIGUITA

---

## ¿Qué hace este proyecto?

Lee un dataset de Netflix descargado de Kaggle y genera:
- Estadísticas generales (total de películas, series, países)
- Top 5 de países con más contenido
- Gráficas guardadas como imágenes PNG

## Dataset

- **Fuente:** [Netflix Movies and TV Shows - Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Archivo esperado:** `netflix_titles.csv` en la raíz del proyecto
- **Registros:** aprox 1800 títulos

Descarga el archivo CSV desde Kaggle y colócalo en la misma carpeta que el `Dockerfile` antes de continuar.

---

## Requisitos previos

Solo necesitas tener instalado **Docker Desktop**:

- [Descargar Docker Desktop](https://www.docker.com/products/docker-desktop/)
- Verifica que esté corriendo antes de ejecutar los comandos

No necesitas instalar Python ni ninguna librería adicional.

---

## Cómo ejecutarlo (con Docker)

### 1. Clona o descarga el proyecto

```bash
git clone <url-del-repositorio>
cd <nombre-de-la-carpeta>
```

### 2. Asegúrate de tener el dataset

Descarga `netflix_titles.csv` desde Kaggle y colócalo en la raíz del proyecto.

### 3. Construye la imagen

```bash
docker build -t netflix-analisis .
```

### 4. Ejecuta el contenedor y copia las gráficas

```bash
# Correr el análisis
docker run --name netflix-run netflix-analisis

# Copiar las gráficas a tu carpeta actual
docker cp netflix-run:/app/resultado_tipos.png .
docker cp netflix-run:/app/resultado_paises.png .

# Limpiar el contenedor
docker rm netflix-run
```

Las gráficas aparecerán en la misma carpeta del proyecto.

---

## Resultados

Al ejecutar el script se generan dos archivos en la carpeta del proyecto:

| Archivo | Contenido |
|---|---|
| `resultado_tipos.png` | Gráfica: Películas vs Series |
| `resultado_paises.png` | Gráfica: Top países con más contenido |

---

## Tecnologías

| Herramienta | Uso |
|---|---|
| Python 3.11 | Lenguaje principal |
| Pandas | Análisis de datos |
| Matplotlib | Generación de gráficas |
| Docker | Contenerización |

---

## ¿Por qué Docker?

Sin Docker, cualquier persona que quiera correr este proyecto tendría que instalar Python, instalar las librerías correctas.

Con Docker, solo necesita dos comandos y funciona en cualquier computador. Eso es lo que hace Docker tan poderoso: empaqueta la aplicación **con todo lo que necesita** para correr.
