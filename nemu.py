import libMat_la
import os
def system_clenan():
    os.system('cls' if os.name == 'nt' else 'clear')    
op=0
a=[[0,0],[0,0],[0,0],[0,0]]
b=[[0,0],[0,0],[0,0],[0,0]]
r =[[0,0],[0,0],[0,0],[0,0]]
signo = "+"
while op != 5:
    system_clenan()
    print("1 leer matriz A")
    print("2 leer matriz B")
    print("3 imprimir Resultado")
    print("4 calculadora")
    print("5 salir")
    op = int(input("inserta la opcion que deseas "))
    if op == 1:
        m = libMat_la.leer_matriz(a)
    elif op == 2:
        x = libMat_la.leer_matriz(b)
    elif op == 3:
        libMat_la.imprimir_matriz(a , signo, b, r)
    elif op == 4:
        r, signo = libMat_la.calculadora(a,b, signo)

    elif op == 5:
        print("Salir")