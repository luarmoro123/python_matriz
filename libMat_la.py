def leer_matriz(matriz):
    for i in range(0,4,1):
        for j in range(0,2,1):
            matriz[i][j] = int(input(f"ingresa el elemento [{i + 1}][{j + 1}]: "))
    return matriz
def calculadora(matriz1 ,matriz2, signo):
    print("1 Sumar +")
    print("2 Restar -")
    print("3 Multiplicar *")
    op2 = int(input("inserta la opcion que deseas "))
    if op2 == 1:
        signo = "+"
        return sumar(matriz1 ,matriz2), signo
        
    elif op2 == 2:
        signo = "-"
        return resta(matriz1 ,matriz2), signo
        
    elif op2 ==3:
        signo = "*"
        return mult(matriz1 ,matriz2), signo
        
    elif op2 > 3 :
        print("opcion no valida")

def sumar(m1,m2):
    r =[[0,0],[0,0],[0,0],[0,0]]
    for i in range(0,4,1):
        for j in range(0,2,1):
            r[i][j] = m1[i][j] + m2[i][j]
    return r

def resta(m1,m2):
    r =[[0,0],[0,0],[0,0],[0,0]]
    for i in range(0,4,1):
        for j in range(0,2,1):
            r[i][j] = m1[i][j] - m2[i][j]
    return r

def mult(m1,m2):
    r =[[0,0],[0,0],[0,0],[0,0]]
    for i in range(0,4,1):
        for j in range(0,2,1):
            r[i][j] = m1[i][j] * m2[i][j]
    return r

def imprimir_matriz(a , signo, b,  r):
    for i in range(0,4,1):
        print(a[i])
    print(signo)
    for i in range(0,4,1):
        print(b[i])
    print ("=")
    for i in range(0,4,1):
        print(r[i])
    input("presiona enter para continuar")
        