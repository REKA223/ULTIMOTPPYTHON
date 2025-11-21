from os import system
from core.datos import Datos
from core.analizador import analizador
from core.graficador import graficador
from core.controlador import validar, menu

def main():
    
    
    datos = Datos()
    df = datos.Datos

    a = analizador(df)
    g = graficador()
    menu()
    op=validar(1,3)
    while op!=3:
        if op==1:
            #print("Películas en español:", a.cant_peliculas_espaniol())
            print("Promedio de popularidad por idioma:")
            for idioma, promedio in a.promedio_popularidad_por_idioma()["popularidad_promedio"].items():
                print(f"{idioma:>6} | {promedio:6.2f}")

            print("\nCantidad de películas por idioma:")
            for idioma, cantidad in sorted(a.peliculas_por_idioma_dict().items(), key=lambda x: x[1], reverse=True):
                print(f"{idioma:>6} | {cantidad}")

            print("\nTop 5 idiomas por popularidad promedio:")
            for idioma, promedio in a.top_idiomas_por_popularidad(5):
                print(f"- {idioma}: {promedio:.2f}")
        elif op==2:
            print("\nMostrando gráfico de películas por año.")
            g.graficar_peliculas_por_anio_barras(a.peliculas_por_anio())
        input()#mini pausa antes de borrar pantalla
        system("cls")#limpiio pantalla
        menu()
        op=validar(1,3)
        
if __name__ == "__main__":
    main()
