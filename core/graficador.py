#esta clase se ocupa de graficar datos del dataframe
import matplotlib.pyplot as g

class graficador:
    def __init__(self):
        pass
    
    #recibe un datagrame con la cantidad de peliculas por año y lo grafica en barras
    def graficar_peliculas_por_anio_barras(self, datos): #grafico el primero
        g.figure(figsize=(16, 6)) 
        g.bar(datos["anio_estreno"], datos["cantidad_peliculas"])
        g.xlabel("Año de estreno")
        g.ylabel("Cantidad de peliculas")
        g.title("Cantidad de peliculas por año de estreno")
        g.tight_layout()
        g.show()

    def graficar_scatter_pop_vs_votos(self, x_votos, y_pop): #grafico el segundo
        g.figure(figsize=(10, 6))
        g.scatter(x_votos, y_pop, alpha=0.6)
        g.xlabel("Cantidad de votos")
        g.ylabel("Popularidad")
        g.title("Relacion entre cantidad de votos y popularidad")
        g.tight_layout()
        g.show()

    def graficar_hist_popularidad(self, serie_pop): #grafico el tercero
        g.figure(figsize=(10, 6))
        g.hist(serie_pop, bins=30)
        g.xlabel("Popularidad")
        g.ylabel("Frecuencia")
        g.title("Distribucion de popularidad")
        g.tight_layout()
        g.show()