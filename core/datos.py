#clase que se encarga de gestionar los datos del archivo csv
import pandas as pd
from pathlib import Path

class Datos:
    #atributo privado
    __datos=None
    
    #propiedades publicas
    def get_datos(self):
        return self.__datos
    def set_datos(self,value):
        if value is not None:
            self.__datos=value
        else:
            raise ValueError("Error en la asignacion del dataframe")
    Datos = property(get_datos,set_datos)
    
    def __init__(self):
        self.Datos=self.__cargar()#cargamos el data frame con pandas
    
    #funcion para leer el archivo csv de peliculas y transformar con pandas a dataframe
    def __cargar(self):
        ruta = Path(__file__).resolve().parent.parent / "Latest 2025 movies Datasets.csv"
        datos = pd.read_csv(ruta)
        return self.__transformar(datos)
    
    
    #se manipula el dataframe para modificarlo y tener uno personalizado
    def __transformar(self, df):
        #TRANSFORMACION 1)renombramos a español los nombres de columnas que orignalmente son en ingles
        df = df.rename(columns={
            "title": "titulo",
            "release_date": "fecha_estreno",
            "original_language": "idioma_original",
            "popularity": "popularidad",
            "vote_count": "cantidad_votos",
            "vote_average": "promedio_votos",
            "overview":"resumen",
        })
        
        #TRANSFORMACION 2) la columna de fecha de estreno la parseamos a datetime
        df["fecha_estreno"] = pd.to_datetime(df["fecha_estreno"], errors="coerce")
        #TRANSFORMACION 3) crea columnas derivadas de la fecha de dia año y mes de estreno
        df["dia_estreno"] = df["fecha_estreno"].dt.day
        df["anio_estreno"] = df["fecha_estreno"].dt.year
        df["mes_estreno"] = df["fecha_estreno"].dt.month

        # TRANSFORMACION 4) filtrado condicional
        #descarto filas sin popularidad o año, al menos 1 voto
        filtrado_condicional = (
            df["popularidad"].notna() &
            df["anio_estreno"].notna() &
            (df["cantidad_votos"] > 0)
        )
        df = df.loc[filtrado_condicional].copy()

        # TRANSFORMACION 5) eliminacion de filas/columnas
        #drop de columna no utilizada en el análisis
        if "resumen" in df.columns:
            df = df.drop(columns=["resumen"])

        #elimino duplicados por titulo y anio_estreno
        df = df.drop_duplicates(subset=["titulo", "anio_estreno"])

        return df
    
    def cargar_tabla_html(self, url: str, idx: int = 0):
        try:
            tablas = pd.read_html(url)  #aca deberiamos de pasarle al programa la direccion del sitio web que queremos analizar
            return tablas[idx]
        except Exception as e:
            print(f"No se pudo leer la tabla HTML: {e}")
            return None

    def fusionar_por_titulo(self, df_extra, columna_titulo_extra: str, how="left"):
        if df_extra is None or columna_titulo_extra not in df_extra.columns:
            return self.Datos
        base = self.Datos.copy()
        temporal = df_extra.rename(columns={columna_titulo_extra: "titulo"})
        #por ej si la tabla se trae pais y presupuesto, se fusionan por titulo
        return base.merge(temporal, on="titulo", how=how)

if __name__ == "__main__":
    datos = Datos()
    print(datos.Datos.columns)
    print(datos.Datos.head())