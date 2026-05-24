from collections import deque
from semantica import consultar_cubo, registrar_error_semantico

# Pilas
pila_operandos = []
pila_operadores = []
pila_tipos = []

# Fila de cuadruplos
fila_cuadruplos = deque()

# Contador para temporales
contador_temporales = 0

# Nuevo temporal
def nuevo_temporal():
    global contador_temporales
    contador_temporales += 1
    return f"t{contador_temporales}"

# Agregar cuadruplo a la fila
def agregar_cuadruplo(operador, operando1, operando2, resultado):
    cuadruplo = (operador, operando1, operando2, resultado)
    fila_cuadruplos.append(cuadruplo)

# Imprimir cuadruplos
def imprimir_cuadruplos():
    print("Cuádruplos generados:")
    for i, cuadruplo in enumerate(fila_cuadruplos):
        print(f"{i}: {cuadruplo}")

# Generar cuadruplo
def generar_cuadruplo():
    operador = pila_operadores.pop()
    operando_der = pila_operandos.pop()
    tipo_der = pila_tipos.pop()
    operando_izq = pila_operandos.pop()
    tipo_izq = pila_tipos.pop()
    tipo_resultado = consultar_cubo(tipo_izq, tipo_der, operador)
    if tipo_resultado == "error":
        registrar_error_semantico(f"Operación {tipo_izq} {operador} {tipo_der} no válida")
    else:
        temp = nuevo_temporal()
        agregar_cuadruplo(operador, operando_izq, operando_der, temp)
        pila_operandos.append(temp)
        pila_tipos.append(tipo_resultado)


# Resetear cuadruplos
def resetear_cuadruplos():
    global contador_temporales
    contador_temporales = 0
    pila_operandos.clear()
    pila_operadores.clear()
    pila_tipos.clear()
    fila_cuadruplos.clear()