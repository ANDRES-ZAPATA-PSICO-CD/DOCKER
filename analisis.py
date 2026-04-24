import matplotlib
matplotlib.use('Agg')  # backend sin pantalla, necesario en Docker
import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("ANÁLISIS DE NETFLIX - EQUIPO 8")
print("=" * 50)

# Leer el archivo CSV
df = pd.read_csv("netflix_titles.csv")

print("\n ESTADÍSTICAS GENERALES")
print(f"Total de títulos: {len(df)}")
print(f"Películas: {(df['type'] == 'Movie').sum()}")
print(f"Series: {(df['type'] == 'TV Show').sum()}")
print(f"Países diferentes: {df['country'].nunique()}")

print("\n 5 PAÍSES CON MÁS CONTENIDO")
top_paises = df['country'].value_counts().head(5)
print(top_paises)

print("\n CONTENIDO LANZADO POR AÑO ")
ultimos_anios = df[df['release_year'] >= 2014]['release_year'].value_counts().sort_index()
print(ultimos_anios)

plt.figure(figsize=(8, 5))
df['type'].value_counts().plot(kind='bar', color=['#2496ED', '#0DB7ED'])
plt.title('Películas vs Series en Netflix')
plt.xlabel('Tipo')
plt.ylabel('Cantidad')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('/app/resultado_tipos.png')
plt.close()
print("Grafica guardada: resultado_tipos.png")

plt.figure(figsize=(10, 5))
top_paises.plot(kind='barh', color='#2496ED')
plt.title('Top 5 Países con más Contenido en Netflix')
plt.xlabel('Cantidad de títulos')
plt.tight_layout()
plt.savefig('/app/resultado_paises.png')
plt.close()
print("Grafica guardada: resultado_paises.png")

print("\n" + "=" * 50)