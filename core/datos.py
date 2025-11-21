#core/datos.py
#clase que se encarga de gestionar los datos del archivo csv
#cumple con el punto TRANSFORMACION A DATAFRAME

import pandas as p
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
    Datos=property(get_datos,set_datos)
    
    def __init__(self):
        self.Datos=self.__cargar()#cargamos el data frame con padas
    
    #funcion para leer el archivo csv de peliculas y transformar con pandas a dataframe
    def __cargar(self):
        ruta = Path(__file__).resolve().parent.parent / "Latest 2025 movies Datasets.csv"
        datos = p.read_csv(ruta)
        #print(type(datos))
        return self.__transformar(datos)
    
    
    #se manipula el dataframe 3 veces para modificarlo y tener uno personalizado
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
        df["fecha_estreno"] = p.to_datetime(df["fecha_estreno"], errors="coerce")
        #TRANSFORMACION 3) crea columnas derivadas de la fecha de dia año y mes de estreno
        df["dia_estreno"] = df["fecha_estreno"].dt.day
        df["anio_estreno"] = df["fecha_estreno"].dt.year
        df["mes_estreno"] = df["fecha_estreno"].dt.month

        return df

if __name__ == "__main__":
    datos = Datos()
    print(datos.Datos.columns)
    print(datos.Datos.head())