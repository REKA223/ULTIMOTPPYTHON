def validar(valor1,valor2):
    op=int(input(":"))
    while(op<valor1 or op>valor2 ):
        print("Error.")
        op=int(input(":"))
    return op

def menu():
    print("\nBienvenido!\n")
    print("1_Mostrar metricas\n2_Mostrar gráfico de películas por año\n3_Salir")
