#clase que se ocupa del analisis y metricas sobre el dataframe que nos da la clase datos
import numpy as np
from numpy import polyfit
import pandas as pd

class analizador:
    __datos=None
    def __init__(self,dataframe):
        self.__datos=dataframe
    #estas son las 2 metricas estadisticas del punto 8 de analisis y metricas
    def cant_peliculas_espaniol(self):
        filtro=self.__datos["idioma_original"]=="es"
        return int(filtro.sum())
    
    def promedio_popularidad_por_idioma(self): #calculo el promedio de popularidad por idioma
        return self.__datos.groupby("idioma_original")[["popularidad"]].mean().rename(columns={"popularidad": "popularidad_promedio"})

    def peliculas_por_anio(self): #calculo el total de peliculas por anio
        return self.__datos.groupby("anio_estreno")[["titulo"]].count().reset_index().rename(columns={"titulo": "cantidad_peliculas"})

    #uso de listas, tuplas y diccionario
    def peliculas_por_idioma_dict(self):
        conteo = self.__datos["idioma_original"].value_counts()
        idiomas_dict = dict(conteo)
        return idiomas_dict

    def top_idiomas_por_popularidad(self, n=5): #juntamos los idiomas por popularidad, destacando un top
        serie = (self.__datos.groupby("idioma_original")["popularidad"].mean().sort_values(ascending=False))
        lista_tuplas = list(serie.items())
        return lista_tuplas[:n]
    
    def popularidad_normalizada(self): #transformo los valores entre 0 y 1 para comparar de manera relativa
        x = self.__datos["popularidad"].to_numpy(dtype=float)
        min_x, max_x = np.nanmin(x), np.nanmax(x)
        norm = (x - min_x) / (max_x - min_x) if max_x > min_x else np.zeros_like(x)
        # devuelvo una Serie alineada al DF
        return pd.Series(norm, index=self.__datos.index, name="popularidad_norm")

    #score vectorizado (pondera popularidad por log de votos)
    def score_popularidad(self):
        votos = self.__datos["cantidad_votos"].to_numpy(dtype=float)
        pop = self.__datos["popularidad"].to_numpy(dtype=float)
        score = pop * np.log1p(np.clip(votos, 0, None))
        return pd.Series(score, index=self.__datos.index, name="score_pop")

    #helper para el scatter
    def datos_scatter_pop_vs_votos(self):
        df = self.__datos
        return df["cantidad_votos"], df["popularidad"]

    #helper para histograma
    def serie_popularidad(self):
        return self.__datos["popularidad"].dropna()
    
    def regresion_simple_pop_vs_votos(self):
         #me quedo solo con las filas que tienen votos y popularidad
        req = {"popularidad", "cantidad_votos"}
        if not req.issubset(self.__datos.columns):
            return None

        df = self.__datos.dropna(subset=list(req))
        if df.empty:
            return None

        #x: votos, y: popularidad, convertidos a arrays 
        x = df["cantidad_votos"].to_numpy(dtype=float)
        y = df["popularidad"].to_numpy(dtype=float)

        #m = pendiente, b = intercepto
        m, b = np.polyfit(x, y, 1)

        #calculo de R al cuadrado para medir que tan bien se ajusta el modelo
        y_pred = m * x + b
        ss_res = float(((y - y_pred) ** 2).sum())
        ss_tot = float(((y - y.mean()) ** 2).sum())
        r2 = 1 - ss_res / ss_tot if ss_tot > 0 else 0.0

        return {"m": m, "b": b, "r2": r2, "n": int(len(df))}