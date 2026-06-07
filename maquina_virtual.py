from cuadruplos import fila_cuadruplos
from memoria import tabla_constantes
from semantica import directorio_funciones

def ejecutar():
    memoria = {}
    pointer = 0
    pila_llamadas = []

    for valor, dir in tabla_constantes.items():
        memoria[dir] = valor

    while pointer  < len(fila_cuadruplos):
        cuadruplo = fila_cuadruplos[pointer]
        operacion, operando1, operando2, resultado = cuadruplo
        match operacion:
            case "=":
                memoria[resultado] = memoria[operando1]
            case "+":
                memoria[resultado] = memoria[operando1] + memoria[operando2]
            case "-":  
                memoria[resultado] = memoria[operando1] - memoria[operando2]
            case "*":
                memoria[resultado] = memoria[operando1] * memoria[operando2]
            case "/":
                memoria[resultado] = memoria[operando1] / memoria[operando2]
            case ">":
                if memoria[operando1] > memoria[operando2]:
                    memoria[resultado] = 1
                else:
                    memoria[resultado] = 0
            case "<":
                if memoria[operando1] < memoria[operando2]:
                    memoria[resultado] = 1
                else:
                    memoria[resultado] = 0
            case "!=":
                if memoria[operando1] != memoria[operando2]:
                    memoria[resultado] = 1
                else:
                    memoria[resultado] = 0
            case "==":
                if memoria[operando1] == memoria[operando2]:
                    memoria[resultado] = 1
                else:
                    memoria[resultado] = 0
            case "GOTO":
                pointer = resultado
                continue
            case "GOTOF":
                if memoria[operando1] == 0:
                    pointer = resultado
                    continue
            case "escribe":
                if isinstance(operando1, str): #and operando1.startswith('"') and operando1.endswith('"'):
                    print(operando1[1:-1],end = " ")  # Imprime el texto sin las comillas
                else:
                    print(memoria[operando1])
            case "ERA":
                pass
            case "PARAM":
                memoria[resultado] = memoria[operando1]
            case "GOSUB":
                pila_llamadas.append(pointer+1)
                pointer = directorio_funciones[operando1]["direccion_inicio"]
                continue
            case "ENDFUNC":
                pointer = pila_llamadas.pop()
                continue
            case "RETURN":
                pointer = pila_llamadas.pop()
                continue
            case "FIN":
                break
                
            case _:
                print(f"operación no reconocida {operacion}")
        pointer += 1