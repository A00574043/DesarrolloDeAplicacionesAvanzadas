from parser import parser, get_hubo_error
from semantica import get_error_semantico, resetear_error_semantico, tabla_global, directorio_funciones
from cuadruplos import imprimir_cuadruplos, resetear_cuadruplos
from maquina_virtual import ejecutar

# ejemplo_programa = """
# programa ejemplo;
# vars
#     resultado : entero;
# entero suma(a : entero, b : entero) {
#     {
#     }
#     regresa a + b;
# };
# inicio
# {
#     resultado = suma(3, 7);
#     escribe("La suma es: ", resultado);
# }
# fin
# """

# ============================================================
# TEST DE EJECUCIÓN 1 — Aritmética básica
# Salida esperada: La suma es:  15
# ============================================================
# ejemplo_programa = """
# programa test1;
# vars
#     x, y, resultado : entero;
# inicio
# {
#     x = 10;
#     y = 5;
#     resultado = x + y;
#     escribe("La suma es: ", resultado);
# }
# fin
# """

# ============================================================
# TEST DE EJECUCIÓN 2 — Ciclo mientras (cuenta de 0 a 4)
# Salida esperada: 0  1  2  3  4
# ============================================================
# ejemplo_programa = """
# programa test2;
# vars
#     contador : entero;
# inicio
# {
#     contador = 0;
#     mientras (contador < 5) haz {
#         escribe(contador);
#         contador = contador + 1;
#     };
# }
# fin
# """

# ============================================================
# TEST DE EJECUCIÓN 3 — Condicional si/sino
# Salida esperada: x es mayor que 5
# ============================================================
# ejemplo_programa = """
# programa test3;
# vars
#     x : entero;
# inicio
# {
#     x = 10;
#     si (x > 5) {
#         escribe("x es mayor que 5");
#     } sino {
#         escribe("x es menor o igual a 5");
#     };
# }
# fin
# """

# ============================================================
# TEST DE EJECUCIÓN 4 — Función con regresa
# Salida esperada: La suma es:  10
# ============================================================
# ejemplo_programa = """
# programa test4;
# vars
#     resultado : entero;
# entero suma(a : entero, b : entero) {
#     {
#     }
#     regresa a + b;
# };
# inicio
# {
#     resultado = suma(3, 7);
#     escribe("La suma es: ", resultado);
# }
# fin
# """

# ============================================================
# TEST DE EJECUCIÓN 5 — Función nula (sin retorno)
# Salida esperada: Hola desde la funcion
# ============================================================
ejemplo_programa = """
programa test5;
nula saluda() {
    {
        escribe("Hola desde la funcion");
    }
};
inicio
{
    saluda();
}
fin
"""

# ============================================================
# TEST DE EJECUCIÓN 6 — Programa integral
# Combina ciclo, condicional y aritmética
# Salida esperada:
# Par:  0
# Impar:  1
# Par:  2
# Impar:  3
# Par:  4
# ============================================================
# ejemplo_programa = """
# programa test6;
# vars
#     i, mitad : entero;
# inicio
# {
#     i = 0;
#     mientras (i < 5) haz {
#         mitad = i / 2;
#         si (i > mitad + mitad - 1) {
#             escribe("Par: ", i);
#         } sino {
#             escribe("Impar: ", i);
#         };
#         i = i + 1;
#     };
# }
# fin
# """

parser.parse(ejemplo_programa)

if get_hubo_error() or get_error_semantico():
    print("El programa tiene errores. No se ejecutará.")
else:
    print("El programa es correcto. Cuádruplos generados:")
    imprimir_cuadruplos()
    print("\nEjecutando programa:")
    ejecutar()