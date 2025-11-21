#core/graficador.py
#esta clase se ocupa de graficar datos del dataframe
#cumple con el punto VISUALIZACION CON MATPLOTLIB
import matplotlib.pyplot as g

class graficador:
    def __init__(self):
        pass
    
    #recibe un datagrame con la cantidad de peliculas por año y lo grafica en barras
    def graficar_peliculas_por_anio_barras(self, datos):
        g.figure(figsize=(16, 6)) 
        g.bar(datos["anio_estreno"], datos["cantidad_peliculas"])
        g.xlabel("Año de estreno")
        g.ylabel("Cantidad de películas")
        g.title("Cantidad de películas por año de estreno")
        g.tight_layout()
        g.show()