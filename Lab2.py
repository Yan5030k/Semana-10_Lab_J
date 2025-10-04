import pandas as pd

# 1) Seleccione un dataset propio (CSV) utilizando la página de Kaggle y descárguelo para su uso.
# Ruta a tu CSV descargado de Kaggle
ruta_csv = r"C:\Users\jhoan\OneDrive\Escritorio\UGB\Ciclo IIII 2025\Progra III\Bloque 2\TMDB_movie_dataset_v11.csv"

pd.set_option("display.max_columns", 30)
pd.set_option("display.width", 120)

# --- Carga del dataset ---
df = pd.read_csv(ruta_csv, low_memory=False)
print("Shape:", df.shape)

# 2) Usar describe() de la libería Pandas para resumir la información del dataset.
print("\n=== describe() numérico ===")
print(df.describe())

print("\n=== describe(include='all') (general) ===")
print(df.describe(include="all"))

# 3) Identificar los tipos de datos de cada columna utilizando dtypes y qué tipo de análisis se puede hacer sobre esta información.
print("\n=== dtypes ===")
print(df.dtypes)

num_cols = df.select_dtypes(include="number").columns.tolist()
cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
print("\nNuméricas:", num_cols[:10], "...")
print("Categóricas:", cat_cols[:10], "...")

# Conversión de release_date a datetime para análisis temporal (si existe)
if "release_date" in df.columns:
    df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
    print("\nrelease_date convertido a datetime. Ejemplo:")
    print(df["release_date"].head())

# 4) Mostrar los primeros y últimos registros (head(), tail()) para detectar tendencias.
print("\n=== head(5) ===")
print(df.head(5))
print("\n=== tail(5) ===")
print(df.tail(5))

# Análisis opcional de tendencias por tiempo (películas por año)
if "release_date" in df.columns:
    print("\n=== Películas por año (top 10) ===")
    by_year = df.dropna(subset=["release_date"]).assign(year=df["release_date"].dt.year)
    print(by_year["year"].value_counts().sort_index(ascending=False).head(10))

# 5) Ordenar los resultados (sort_values()) para ver cuáles categorías destacan más o menos.
# Ordenar por una columna numérica relevante (vote_average, popularity, etc.)
candidate_num = None
for c in ["vote_average", "popularity", "vote_count", "revenue", "runtime"]:
    if c in df.columns and pd.api.types.is_numeric_dtype(df[c]):
        candidate_num = c
        break
if candidate_num is None and num_cols:
    candidate_num = num_cols[0]

if candidate_num:
    print(f"\n=== Top 10 por {candidate_num} desc ===")
    print(df.sort_values(by=candidate_num, ascending=False)[[candidate_num] + [c for c in ["title","release_date"] if c in df.columns]].head(10))

# Ordenar y mostrar categorías más frecuentes en columnas tipo lista (genres, spoken_languages)
def top_from_list_column(series, sep=","):
    # Cuenta frecuencias de items en una columna con valores tipo "A, B, C"
    s = (series.dropna()
               .astype(str)
               .str.split(sep)
               .explode()
               .str.strip()
               .replace("", pd.NA)
               .dropna())
    return s.value_counts()

if "genres" in df.columns:
    print("\n=== Géneros más frecuentes ===")
    print(top_from_list_column(df["genres"]).head(15))

if "spoken_languages" in df.columns:
    print("\n=== Idiomas más frecuentes ===")
    print(top_from_list_column(df["spoken_languages"]).head(15))

# 6) Seleccionar una columna y calcular al menos dos de las siguientes medidas: media, mediana, desviación estándar.
target_candidates = [c for c in ["vote_average","runtime","vote_count","popularity","revenue","budget"] if c in df.columns]
if target_candidates:
    target = target_candidates[0]  # Elige la primera columna numérica disponible
    s = pd.to_numeric(df[target], errors="coerce").dropna()

    # Si son montos, filtra ceros para evitar sesgo
    if target in ["revenue","budget"]:
        s = s[s > 0]

    media = s.mean()
    mediana = s.median()
    std = s.std(ddof=1)

    print(f"\n=== Medidas para '{target}' ===")
    print("Media:", media)
    print("Mediana:", mediana)
    print("Desviación estándar:", std)
else:
    print("\nNo hay columnas numéricas adecuadas para calcular estadísticas.")
