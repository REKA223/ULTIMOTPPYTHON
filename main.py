from os import system
from core.datos import Datos
from core.analizador import analizador
from core.graficador import graficador
from core.controlador import validar, menu


def main():
    #carga de datos (renombres, parseos, filtrado, etc. se hacen en Datos)
    datos = Datos()
    df = datos.Datos

    #instancias de análisis y gráficos
    a = analizador(df)
    g = graficador()

    print("\nBienvenido/a!")
    print(f"\nNuestro dataset cuenta con un total de {len(df)} filas")
    ejecutando = True
    while ejecutando:
        menu(total_filas=len(df))
        op = validar(1, 8)

        if op == 1:
            # ---------- METRICAS ----------
            print("\nPromedio de popularidad por idioma:")
            promedio_idioma = a.promedio_popularidad_por_idioma()
            #asumo que devuelve una Serie o DF con columna 'popularidad_promedio'
            if hasattr(promedio_idioma, "to_dict"):
                #si es Serie o DF, lo convierto a dict para iterar
                try:
                    items = promedio_idioma["popularidad_promedio"].items()
                except Exception:
                    items = promedio_idioma.items()
            else:
                items = promedio_idioma.items()

            for idioma, prom in items:
                print(f"{idioma:>10} | {prom:6.2f}")

            print("\nCantidad de peliculas por idioma:")
            for idioma, cant in sorted(
                a.peliculas_por_idioma_dict().items(),
                key=lambda x: x[1],
                reverse=True
            ):
                print(f"{idioma:>10} | {cant}")

            print("\nTop 5 idiomas por popularidad promedio: ")
            for idioma, prom in a.top_idiomas_por_popularidad(5):
                print(f"{idioma:>10} | {prom:6.2f}")

        elif op == 2:
            # ---------- BARRAS: peliculas por año ----------
            print("\nMostrando grafico de peliculas por año")
            datos_por_anio = a.peliculas_por_anio()
            g.graficar_peliculas_por_anio_barras(datos_por_anio)

        elif op == 3:
            # ---------- HISTOGRAMA ----------
            print("\nMostrando histograma de popularidad")
            serie = a.serie_popularidad()
            g.graficar_hist_popularidad(serie)

        elif op == 4:
            # ---------- SCATTER votos vs popularidad ----------
            print("\nMostrando scatter Popularidad vs Votos")
            x_votos, y_pop = a.datos_scatter_pop_vs_votos()
            g.graficar_scatter_pop_vs_votos(x_votos, y_pop)

        elif op == 5:
            # ---------- NUMPY: NORMALIZACION ----------
            print("\nNormalizando columna 'popularidad' con NumPy (escala 0–1)")
            serie_norm = a.popularidad_normalizada()
            df["popularidad_norm"] = serie_norm
            #muestro 5 filas de ejemplo
            columnas_mostrar = [c for c in ["titulo", "popularidad", "popularidad_norm"] if c in df.columns]
            print(df[columnas_mostrar].head().to_string(index=False))

        elif op == 6:
            # ---------- WEB SCRAPING ----------
            print("\nWeb scraping: lectura de una tabla HTML")
            url = input("Ingrese URL de una página con una tabla HTML (o presione Enter para cancelar): ").strip()
            if not url:
                print("No se ingreso URL. Se omite el scraping.")
            else:
                extra = datos.cargar_tabla_html(url)
                if extra is not None and not extra.empty:
                    print("\nPreview de la tabla obtenida: ")
                    print(extra.head().to_string(index=False))
                else:
                    print("No se pudo obtener la tabla o vino vacia.")

        elif op == 7:
            # ---------- APRENDIZAJE SUPERVISADO ----------
            print("\nRegresion lineal Popularidad ~ Votos (minimos cuadrados)")
            res = a.regresion_simple_pop_vs_votos()
            if res is None:
                print("No se pudo entrenar el modelo (faltan columnas o datos suficientes).")
            else:
                m = res["m"]
                b = res["b"]
                r2 = res["r2"]
                n = res["n"]
                print(f"Recta ajustada: popularidad ≈ {m:.4f} * votos + {b:.4f}")
                print(f"Coeficiente de determinacion R²: {r2:.3f}  (n = {n})")
                print("Conclusion:", end=" ")
                if r2 >= 0.5:
                    print("Existe una relacion moderada/fuerte entre la cantidad de votos y la popularidad.")
                else:
                    print("La relacion entre votos y popularidad es debil en este dataset.")

        elif op == 8:
            print("\nGracias! Fin del programa.")
            ejecutando = False

        input("\nPresione la tecla Enter para continuar")
        try:
            system("cls")   
        except Exception:
            pass            


if __name__ == "__main__":
    main()

