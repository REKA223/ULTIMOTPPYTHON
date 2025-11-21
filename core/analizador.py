#core/analizador
#clase que se ocupa del analisis y metricas sobre el dataframe que nos da la clase datos

class analizador:
    __datos=None
    def __init__(self,dataframe):
        self.__datos=dataframe
    #estas son las 2 metricas estadisticas del punto 8 de analisis y metricas
    def cant_peliculas_espaniol(self):
        filtro=self.__datos["idioma_original"]=="es"
        return int(filtro.sum())
    
    def promedio_popularidad_por_idioma(self):
        return self.__datos.groupby("idioma_original")[["popularidad"]].mean().rename(columns={"popularidad": "popularidad_promedio"})

    def peliculas_por_anio(self):
        return self.__datos.groupby("anio_estreno")[["titulo"]].count().reset_index().rename(columns={"titulo": "cantidad_peliculas"})

    #uso de listas, tuplas y diccionario
    def peliculas_por_idioma_dict(self):
        conteo = self.__datos["idioma_original"].value_counts()
        idiomas_dict = dict(conteo)
        return idiomas_dict

    def top_idiomas_por_popularidad(self, n=5):
        serie = (self.__datos.groupby("idioma_original")["popularidad"].mean().sort_values(ascending=False))
        lista_tuplas = list(serie.items())
        return lista_tuplas[:n]