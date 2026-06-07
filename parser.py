import ply.yacc as yacc
from scanner import tokens
from semantica import (
    tabla_global,
    directorio_funciones,
    consultar_cubo,
    agregar_variable_global,
    agregar_funcion,
    agregar_parametro,
    agregar_variable_local,
    registrar_error_semantico,
    resetear_error_semantico,
    get_error_semantico,
    obtener_tipo_variable,
    obtener_direccion_variable
)
from cuadruplos import (
    generar_cuadruplo,
    resetear_cuadruplos,
    agregar_cuadruplo,
    imprimir_cuadruplos,
    pila_operadores,
    pila_operandos,
    pila_tipos,
    fila_cuadruplos,
    rellenar_salto,
    pila_saltos)
from memoria import(
    asignar_direccion,
    consultar_constante
)

#variable global
funcion_actual = None
num_param = 0
nombre_func_llamada = None


#Definición de la gramática
#----------------------------------
# Programa
def p_programa(p):
    'programa : PROGRAMA ID PUNTOYCOMA goto_main opt_programa func INICIO main_dir cuerpo FIN'
    #print("Programa válido")
    agregar_cuadruplo("FIN", None, None, None)
    pass

def p_goto_main(p):
    'goto_main :'
    pila_saltos.append(len(fila_cuadruplos))
    agregar_cuadruplo("GOTO", None, None, None)

def p_opt_programa(p):
    '''opt_programa : vars
                     | empty'''
    pass

def p_func(p):
    '''func : funcs func
            | empty'''
    pass

def p_main_dir(p):
    'main_dir :'
    if pila_saltos:
        rellenar_salto(pila_saltos.pop(), len(fila_cuadruplos))
#-----------------------------------

#vars
def p_vars(p):
    'vars : VARS ID opt_coma DOSPUNTOS tipo PUNTOYCOMA opt_vars'
    if funcion_actual is None:
        agregar_variable_global(p[2], p[5])
        for id in p[3]:
            agregar_variable_global(id, p[5])
    else:
        agregar_variable_local(funcion_actual, p[2], p[5])
        for id in p[3]:
            agregar_variable_local(funcion_actual, id, p[5])
    #pass

def p_opt_coma(p):
    '''opt_coma : COMA ID opt_coma
                 | empty'''
    if len(p) == 4:
        p[0] = [p[2]] + p[3]
    else:
        p[0] = []
    #pass

def p_opt_vars(p):
    '''opt_vars : ID opt_coma DOSPUNTOS tipo PUNTOYCOMA opt_vars
            | empty'''
    if funcion_actual is None:
        if len(p) == 7:
            agregar_variable_global(p[1], p[4])
            for id in p[2]:
                agregar_variable_global(id, p[4])
    else:
        if len(p) == 7:
            agregar_variable_local(funcion_actual,p[1], p[4])
            for id in p[2]:
                agregar_variable_local(funcion_actual,id, p[4])
    #pass

#-----------------------------------

#tipo
def p_tipo(p):
    '''tipo : ENTERO
            | FLOTANTE'''
    p[0] = p[1].lower()
    pass

#-----------------------------------

#cuerpo
def p_cuerpo(p):
    'cuerpo : ABRIRLLAVE opt_cuerpo_estatuto CERRARLLAVE'
    pass

def p_opt_cuerpo_estatuto(p):
    '''opt_cuerpo_estatuto : estatuto opt_cuerpo_estatuto
                            | empty'''
    pass

#-----------------------------------

#asigna
def p_asigna(p):
    'asigna : ID ASIGNACION expresion PUNTOYCOMA'
    tipoID = obtener_tipo_variable(p[1],funcion_actual)
    tipoEXP = pila_tipos.pop()
    EXP = pila_operandos.pop()
    consulta = consultar_cubo(tipoID, tipoEXP, p[2])
    if consulta == "error":
        registrar_error_semantico(f"La asignación de un {tipoID} con un {tipoEXP} no es posible")
    else:
        dir_destino = obtener_direccion_variable(p[1], funcion_actual)
        agregar_cuadruplo(p[2], EXP, None, dir_destino)
    
    
    #pila_operandos.append(p[1])
    #pila_tipos.append(tipoID)
    #pila_operadores.append(p[2])
    #pass

#-----------------------------------

#estatuto
def p_estatuto(p):
    '''estatuto : asigna
                | condicion
                | ciclo
                | llamada PUNTOYCOMA
                | imprime
                | ABRIRCORCHETE opt_estatuto CERRARCORCHETE'''
    pass

def p_opt_estatuto(p):
    '''opt_estatuto : estatuto opt_estatuto
                     | empty'''
    pass

#------------------------------------

#imprime
def p_imprime(p):
    'imprime : ESCRIBE ABRIRPARENTESIS opt_imprime CERRARPARENTESIS PUNTOYCOMA'
    pass

def p_opt_imprime(p):
    '''opt_imprime : expresion punto_imprimir_expresion rev_imprime
                    | LETRERO punto_imprimir_letrero rev_imprime'''
    
    # if isinstance(p[1], str) and p[1].startswith('"'):
    #     agregar_cuadruplo("escribe", p[1], None, None)
    # else:
    #     EXP = pila_operandos.pop()
    #     pila_tipos.pop()
    #     agregar_cuadruplo("escribe", EXP, None, None)
    
    #pass

def p_punto_imprimir_expresion(p):
    'punto_imprimir_expresion :'
    agregar_cuadruplo("escribe", pila_operandos.pop(), None, None)
    pila_tipos.pop()
    pass

def p_punto_imprimir_letrero(p):
    'punto_imprimir_letrero :'
    agregar_cuadruplo("escribe", p[-1], None, None)
    pass

#def p_opt_imprime_helper(p):
#    'opt_imprime_helper:'
#    pass

def p_rev_imprime(p):
    '''rev_imprime : COMA opt_imprime
                    | empty'''
    pass

#-----------------------------------

#ciclo
def p_ciclo(p):
    'ciclo : MIENTRAS ciclo_punto_prev_exp ABRIRPARENTESIS expresion ciclo_punto_post_exp CERRARPARENTESIS HAZ cuerpo ciclo_punto_regreso PUNTOYCOMA'
    pass

def p_ciclo_punto_prev_exp(p):
    'ciclo_punto_prev_exp :'
    pila_saltos.append(len(fila_cuadruplos))
    pass

def p_ciclo_punto_post_exp(p):
    'ciclo_punto_post_exp :'
    pila_saltos.append(len(fila_cuadruplos))
    agregar_cuadruplo("GOTOF", pila_operandos.pop(),None,None)
    pila_tipos.pop()
    pass

def p_ciclo_punto_regreso(p):
    'ciclo_punto_regreso :'
    rellenar_salto(pila_saltos.pop(),len(fila_cuadruplos)+1)
    agregar_cuadruplo("GOTO",None,None,pila_saltos.pop())
    pass

#-----------------------------------

#condicion
def p_condicion(p):
    'condicion : SI ABRIRPARENTESIS expresion cond_punto_exp CERRARPARENTESIS cuerpo opt_condicion PUNTOYCOMA'
    pass

def p_cond_punto_exp(p):
    'cond_punto_exp :'
    pila_saltos.append(len(fila_cuadruplos))
    agregar_cuadruplo("GOTOF", pila_operandos.pop(), None, None)
    pila_tipos.pop()
    pass

def p_opt_condicion(p):
    '''opt_condicion : SINO cond_punto_else cuerpo cond_punto_fin
                     | empty cond_punto_no_else'''
    pass

def p_cond_punto_else(p):
    'cond_punto_else :'
    agregar_cuadruplo("GOTO", None, None, None)
    rellenar_salto(pila_saltos.pop(),len(fila_cuadruplos))
    pila_saltos.append(len(fila_cuadruplos)-1)
    pass

def p_cond_punto_fin(p):
    'cond_punto_fin :'
    rellenar_salto(pila_saltos.pop(), len(fila_cuadruplos))
    pass

def p_cond_punto_no_else(p):
    'cond_punto_no_else :'
    rellenar_salto(pila_saltos.pop(), len(fila_cuadruplos))
    pass

#------------------------------------

#expresion
def p_expresion(p):
    'expresion : exp opt_expresion'
    pass

def p_opt_expresion(p):
    '''opt_expresion : MAYORQUE exp
                     | MENORQUE exp
                     | DESIGUAL exp
                     | IGUAL exp
                     | empty'''
    
    if len(p) == 3:
        pila_operadores.append(p[1])
        generar_cuadruplo()
    #pass

#------------------------------------

#cte
def p_cte(p):
    '''cte : CTE_ENT
            | CTE_FLOT'''
    p[0] = p[1]
    #pass

#------------------------------------

#exp
def p_exp(p):
    'exp : termino opt_exp'
    pass

def p_opt_exp(p):
    '''opt_exp : MAS exp
                | MENOS exp
                | empty'''
    
    if len(p) == 3:
        pila_operadores.append(p[1])
        generar_cuadruplo()
    #pass

#------------------------------------

#termino
def p_termino(p):
    'termino : factor opt_termino'
    pass

def p_opt_termino(p):
    '''opt_termino : POR termino
                    | ENTRE termino
                    | empty'''
    
    if len(p) == 3:
        pila_operadores.append(p[1])
        generar_cuadruplo()
    pass

#------------------------------------

#factor
#--Eliminado por ambigüedad
#def p_factor(p):
#    '''factor : ABRIRPARENTESIS expresion CERRARPARENTESIS
#              | opt_factor opt_factor_signo
#              | llamada'''
#    pass

#def p_opt_factor(p):
#    '''opt_factor : MAS
#                  | MENOS
#                  | empty'''
#    pass

#def p_opt_factor_signo(p):
#    '''opt_factor_signo : ID
#                        | cte'''
#    pass

#Elimina ambigüedad al "empezar" llamada

def p_factor(p):
    '''factor : ABRIRPARENTESIS expresion CERRARPARENTESIS
              | MAS opt_factor_signo
              | MENOS opt_factor_signo
              | ID opt_factor_id
              | cte'''
    if len(p) == 3 and isinstance(p[1],str) and p[1] not in ("+","-"):
        if p[2] is None:
            tipo = obtener_tipo_variable(p[1], funcion_actual)
            if tipo:
                dir = obtener_direccion_variable(p[1],funcion_actual)
                pila_operandos.append(dir)
                pila_tipos.append(tipo)

    if len(p) == 3 and p[1] in ("-", "+"):
        if p[1] == "-":
            pila_operandos.append(0)
            pila_tipos.append("entero")
            pila_operadores.append("-")
            generar_cuadruplo()

    if len(p) == 2:
        if isinstance(p[1], int):
            tipo = "entero"
        else:
            tipo = "flotante"
        dir = consultar_constante(p[1],tipo)
        pila_operandos.append(dir)
        pila_tipos.append(tipo)
    #pass

def p_opt_factor_id(p):
    '''opt_factor_id : factor_era ABRIRPARENTESIS opt_llamada CERRARPARENTESIS factor_gosub
                     | empty'''
    if len(p) == 6:
        p[0] = "llamada"   # marca que SÍ fue llamada
    else:
        p[0] = None        # fue solo un ID

def p_factor_era(p):
    'factor_era :'
    global nombre_func_llamada, num_param
    nombre_func_llamada = p[-1]   # el ID de p_factor
    num_param = 0
    if nombre_func_llamada not in directorio_funciones:
        registrar_error_semantico(f"función '{nombre_func_llamada}' no declarada")
        return
    agregar_cuadruplo("ERA", nombre_func_llamada, None, None)

def p_factor_gosub(p):
    'factor_gosub :'
    global nombre_func_llamada
    func = nombre_func_llamada
    agregar_cuadruplo("GOSUB", func, None, None)
    # empujar el valor de retorno como operando para que la expresión lo use
    dir_ret = directorio_funciones[func]["direccion_retorno"]
    tipo_ret = directorio_funciones[func]["tipo_retorno"]
    pila_operandos.append(dir_ret)
    pila_tipos.append(tipo_ret)

def p_opt_factor_signo(p):
    '''opt_factor_signo : ID
                        | cte'''
    
    if isinstance(p[1], str):
        tipo = obtener_tipo_variable(p[1], funcion_actual)
        dir = obtener_direccion_variable(p[1], funcion_actual)
    else:
        if isinstance(p[1], int):
            tipo = "entero"
        else:
            tipo = "flotante"
        dir = consultar_constante(p[1], tipo)

    pila_operandos.append(dir)
    pila_tipos.append(tipo)
    #pass

#------------------------------------

#funcs
def p_funcs(p):
    'funcs : opt_funcs ID set_funcion_actual ABRIRPARENTESIS opt_loop_funcs CERRARPARENTESIS registra_params ABRIRLLAVE opt_funcs_vars funcs_dir cuerpo opt_return CERRARLLAVE PUNTOYCOMA'
    global funcion_actual 
    #agregar_funcion(p[2], p[1])
    # if p[5] is not None:
    #     for param in p[5]:
    #         agregar_parametro(p[2], param["nombre"],param["tipo"])
    agregar_cuadruplo("ENDFUNC", None, None, None)
    funcion_actual = None
    #pass

def p_set_funcion_actual(p):
    'set_funcion_actual :'
    global funcion_actual
    funcion_actual = p[-1]
    agregar_funcion(p[-1], p[-2])
    if p[-2] != "nula":
        dir = asignar_direccion("global", p[-2])
        directorio_funciones[p[-1]]["direccion_retorno"] = dir


def p_opt_funcs(p):
    '''opt_funcs : NULA
                 | tipo'''
    p[0] = p[1]
    #pass

def p_opt_loop_funcs(p):
    '''opt_loop_funcs : opt_intern_loop_funcs
                      | empty'''
    if p[1] is None:
        p[0] = []
    else:
        p[0] = p[1]
    #pass

def p_opt_intern_loop_funcs(p):
    '''opt_intern_loop_funcs : ID DOSPUNTOS tipo
                          | ID DOSPUNTOS tipo COMA opt_intern_loop_funcs'''
    if len(p) == 4:
        p[0] = [{"nombre" : p[1], "tipo" : p[3]}]
        #agregar_parametro(funcion_actual, p[1], p[3])
    else:
        p[0] = [{"nombre" : p[1], "tipo" : p[3]}] + p[5]
        #agregar_parametro(funcion_actual, p[1], p[3])
    #pass

def p_registra_params(p):
    'registra_params :'
    for param in p[-2]:   # opt_loop_funcs, que viene 2 posiciones atrás
        agregar_parametro(funcion_actual, param["nombre"], param["tipo"])

def p_opt_funcs_vars(p):
    '''opt_funcs_vars : vars
                      | empty'''
    pass

def p_funcs_dir(p):
    'funcs_dir :'
    directorio_funciones[funcion_actual]["direccion_inicio"] = len(fila_cuadruplos)
    pass

def p_opt_return(p):
    '''opt_return : REGRESA expresion PUNTOYCOMA
                  | empty'''
    if len(p) == 4:
        tipo_retorno = directorio_funciones[funcion_actual]["tipo_retorno"]
        if tipo_retorno == "nula":
            registrar_error_semantico(f"función '{funcion_actual}' es nula y no puede retornar un valor")
        else:
            tipo_exp = pila_tipos.pop()
            operando_exp = pila_operandos.pop()
            consulta = consultar_cubo(tipo_retorno, tipo_exp, "=")
            if consulta == "error":
                registrar_error_semantico(f"tipo de retorno '{tipo_retorno}' no coincide con tipo de expresión '{tipo_exp}'")
            else:
                dir_retorno = directorio_funciones[funcion_actual]["direccion_retorno"]
                agregar_cuadruplo("=", operando_exp, None, dir_retorno)
                agregar_cuadruplo("RETURN", None, None, None)
    else:
        if funcion_actual is not None and directorio_funciones[funcion_actual]["tipo_retorno"] != "nula":
            registrar_error_semantico(f"función '{funcion_actual}' debe retornar un valor de tipo '{directorio_funciones[funcion_actual]['tipo_retorno']}'")

    pass

#-------------------------------------

#llamada
def p_llamada(p):
    'llamada : ID llamada_era ABRIRPARENTESIS opt_llamada CERRARPARENTESIS llamada_gosub'
    pass

def p_llamada_era(p):
    'llamada_era :'
    global nombre_func_llamada, num_param
    nombre_func_llamada = p[-1]
    num_param = 0
    agregar_cuadruplo("ERA", p[-1], None, None)
    pass

def p_opt_llamada(p):
    '''opt_llamada : opt_loop_llamada
                    | empty'''
    pass

def p_opt_loop_llamada(p):
    '''opt_loop_llamada : expresion llamada_param
                        | expresion llamada_param COMA opt_loop_llamada'''
    pass

def p_llamada_param(p):
    'llamada_param :'
    dir = pila_operandos.pop()
    pila_tipos.pop()
    global num_param
    num_param+=1

    if num_param - 1 >= len(directorio_funciones[nombre_func_llamada]["parametros"]):
        registrar_error_semantico(f"demasiados argumentos en llamada a función '{nombre_func_llamada}'")
        return
    param = directorio_funciones[nombre_func_llamada]["parametros"][num_param - 1]["direccion"]
    agregar_cuadruplo("PARAM", dir, None, param)
    
    pass

def p_llamada_gosub(p):
    'llamada_gosub :'
    global nombre_func_llamada
    agregar_cuadruplo("GOSUB", nombre_func_llamada, None, None)

#-------------------------------------

#empty
def p_empty(p):
    'empty :'
    pass


#Error
# Bandera global para detectar errores
hubo_error = False
def get_hubo_error():
    global hubo_error
    return hubo_error

def p_error(p):
    global hubo_error
    hubo_error = True
    if p:
        print(f"Error de sintaxis en linea {p.lineno}, token '{p.value}'")
    else:
        print("Error de sintaxis al final del archivo")
    raise SyntaxError("Parseo detenido")

parser = yacc.yacc()

### Pruebas ----------------------------------

#funcion para pruebas
def probar(codigo, id_prueba, descripcion, esperado):
    
    global hubo_error, num_param, nombre_func_llamada
    hubo_error = False
    num_param = 0
    nombre_func_llamada = None
    resetear_error_semantico()
    resetear_cuadruplos()

    tabla_global.clear()
    directorio_funciones.clear()

    print(f"\n{'='*60}")
    print(f"{id_prueba}: {descripcion}")
    print(f"Esperado: {esperado}")
    print(f"{'-'*60}")
    
    try:
        parser.parse(codigo)
    except SyntaxError:
        pass

    print("=====CUÁDRUPLOS=====")
    imprimir_cuadruplos()
        
    obtenido = "RECHAZAR" if hubo_error or get_error_semantico() else "ACEPTAR"
    estado = "PASA" if obtenido == esperado else "FALLA"
    
    print(f"Obtenido: {obtenido}")
    print(f"Estado: {estado}")
    print(f"Tabla global: {tabla_global}")
    print(f"Directorio: {directorio_funciones}")

if __name__ == '__main__':
    print("\n" + "="*60)
    print("INICIO DEL TEST-PLAN")
    print("="*60)
    
    # === PRUEBAS POSITIVAS (deben aceptarse) ===
    
    probar(
        codigo='''
programa p1; 
inicio 
{ 
} 
fin
''',
        id_prueba="TC01",
        descripcion="Programa mínimo válido (sin variables ni estatutos)",
        esperado="ACEPTAR"
    )

    probar(
        codigo='''
programa p2;
vars
    x : entero;
inicio
{
}
fin
''',
        id_prueba="TC02",
        descripcion="Programa con declaración de una variable",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p3;
vars
    x, y, z : entero;
    a, b : flotante;
inicio
{
}
fin
''',
        id_prueba="TC03",
        descripcion="Múltiples variables del mismo tipo y múltiples tipos",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p4;
vars
    x : entero;
inicio
{
    x = 5;
}
fin
''',
        id_prueba="TC04",
        descripcion="Asignación simple con constante entera",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p5;
vars
    a : flotante;
inicio
{
    a = 3.14;
}
fin
''',
        id_prueba="TC05",
        descripcion="Asignación con constante flotante",
        esperado="ACEPTAR"
    )

    #Expresiones aritméticas
    probar(
        codigo='''
programa p6;
vars
    x, y, z : entero;
inicio
{
    z = x + y;
}
fin
''',
        id_prueba="TC06",
        descripcion="Suma de dos identificadores",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p7;
vars
    x, y : entero;
    z : flotante;
inicio
{
    z = x - y;
    z = x * y;
    z = x / y;
}
fin
''',
        id_prueba="TC07",
        descripcion="Operadores aritméticos: resta, multiplicación, división",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p8;
vars
    x, y, z : entero;
inicio
{
    z = (x + y) * 2;
    z = x + y * 2;
}
fin
''',
        id_prueba="TC08",
        descripcion="Expresiones con paréntesis",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p9;
vars
    x : entero;
inicio
{
    x = -5;
    x = +10;
    x = -x;
}
fin
''',
        id_prueba="TC09",
        descripcion="Signos unarios (positivo y negativo) en ID y CTE",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p10;
vars
    x, y : entero;
    z : flotante;
inicio
{
    z = (x + y) * (x - y) / 2;
}
fin
''',
        id_prueba="TC10",
        descripcion="Expresión aritmética compleja con paréntesis anidados",
        esperado="ACEPTAR"
    )

    #estructuras de control
    probar(
        codigo='''
programa p11;
vars
    x, y : entero;
inicio
{
    si (x < y) {
        x = 1;
    };
}
fin
''',
        id_prueba="TC11",
        descripcion="Condicional 'si' simple sin sino",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p12;
vars
    x, y : entero;
inicio
{
    si (x < y) {
        x = 1;
    } sino {
        x = 0;
    };
}
fin
''',
        id_prueba="TC12",
        descripcion="Condicional 'si...sino' completo",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p13;
vars
    x, y : entero;
inicio
{
    si (x == y) { x = 1; };
    si (x != y) { x = 2; };
    si (x > y) { x = 3; };
    si (x < y) { x = 4; };
}
fin
''',
        id_prueba="TC13",
        descripcion="Todos los operadores de comparación (==, !=, >, <)",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p14;
vars
    z : entero;
inicio
{
    mientras (z > 0) haz {
        z = z - 1;
    };
}
fin
''',
        id_prueba="TC14",
        descripcion="Ciclo 'mientras...haz' simple",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p15;
vars
    x, y : entero;
inicio
{
    si (x < y) {
        mientras (x < 10) haz {
            x = x + 1;
        };
    };
}
fin
''',
        id_prueba="TC15",
        descripcion="Estructuras anidadas (ciclo dentro de condicional)",
        esperado="ACEPTAR"
    )

    #Funciones, llamadas e impresion (esperado 19 rechazado)
    probar(
        codigo='''
programa p16;
vars
    x : entero;
inicio
{
    escribe("hola mundo");
}
fin
''',
        id_prueba="TC16",
        descripcion="Estatuto 'escribe' con un letrero (string)",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p17;
vars
    x : entero;
inicio
{
    escribe(x);
    escribe(x + 5);
}
fin
''',
        id_prueba="TC17",
        descripcion="Estatuto 'escribe' con expresiones",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p18;
vars
    x, y : entero;
inicio
{
    escribe("El valor es: ", x, " y ", y);
}
fin
''',
        id_prueba="TC18",
        descripcion="Estatuto 'escribe' con múltiples argumentos (letreros y expresiones)",
        esperado="ACEPTAR"
    )
    
#    probar(
#        codigo='''
#programa p19;
#nula miFuncion() {
#    inicio
#    {
#        escribe("dentro de funcion");
#    }
#    fin
#};
#inicio
#{
#    miFuncion();
#}
#fin
#''',
#        id_prueba="TC19",
#        descripcion="Definición y llamada de función sin parámetros (nula)",
#        esperado="RECHAZAR"
#    )
    
    probar(
    codigo='''
    programa p20;
    nula saluda(a : entero) {
        {
            escribe("Hola");
        }
    };
    inicio
    {
        saluda(5);
    }
    fin
    ''',
        id_prueba="TC20",
        descripcion="Función nula con parámetro (sin regresa) y llamada",
        esperado="ACEPTAR"
    )

#     #Errores de sintaxis (deben rechazarse)
    probar(
        codigo='''
programa p21;
inicio
{
    x = 5
}
fin
''',
        id_prueba="TC21",
        descripcion="Falta punto y coma después de asignación",
        esperado="RECHAZAR"
    )
    
    probar(
        codigo='''
programa p22;
inicio
{
    x = 5;
}
''',
        id_prueba="TC22",
        descripcion="Falta la palabra reservada 'fin'",
        esperado="RECHAZAR"
    )
    
    probar(
        codigo='''
programa p23;
inicio
{
    x = (5 + 3;
}
fin
''',
        id_prueba="TC23",
        descripcion="Paréntesis no balanceados (falta cerrar)",
        esperado="RECHAZAR"
    )
    
    probar(
        codigo='''
programa p24;
inicio
{
    5 = x;
}
fin
''',
        id_prueba="TC24",
        descripcion="Asignación inválida (constante del lado izquierdo)",
        esperado="RECHAZAR"
    )
    
    probar(
        codigo='''
programa p25;
vars
    x : entero
inicio
{
}
fin
''',
        id_prueba="TC25",
        descripcion="Falta punto y coma después de declaración de variable",
        esperado="RECHAZAR"
    )

    #Especiales (26 rechazo esperado)
    probar(
        codigo='''
programa p26;
inicio
{
    x = 5 @ 3;
}
fin
''',
        id_prueba="TC26",
        descripcion="Carácter ilegal '@' (error léxico, no sintáctico)",
        esperado="RECHAZAR"
    )
    
    probar(
        codigo='''
programa p27;
vars
    programador, sinonimo, finito : entero;
inicio
{
    programador = 1;
    sinonimo = 2;
    finito = 3;
}
fin
''',
        id_prueba="TC27",
        descripcion="Identificadores que empiezan con palabras reservadas (programador, sinonimo, finito)",
        esperado="ACEPTAR"
    )
    
    probar(
        codigo='''
programa p28;
vars
    x, y, z : flotante;
    contador : entero;
inicio
{
    contador = 0;
    mientras (contador < 10) haz {
        si (contador == 5) {
            escribe("Mitad: ", contador);
        } sino {
            x = (contador * 2.5) + 1.0;
            y = -x / 2;
            z = (x + y) * (x - y);
            escribe("x=", x, " y=", y, " z=", z);
        };
        contador = contador + 1;
    };
}
fin
''',
        id_prueba="TC28",
        descripcion="Programa integral con todas las características del lenguaje",
        esperado="ACEPTAR"
    )

    probar(
        codigo='''
    programa p29;
    vars
        x : entero;
        x : flotante;
    inicio
    {
    }
    fin
    ''',
        id_prueba="TC29",
        descripcion="Variable global doblemente declarada",
        esperado="RECHAZAR"
    )

    probar(
        codigo="""
programa ejemplo;
vars
    resultado : entero;
entero suma(a : entero, b : entero) {
    {
    }
    regresa a + b;
};
inicio
{
    resultado = suma(3, 7);
    escribe("La suma es: ", resultado);
}
fin
""",
        id_prueba="TC30",
        descripcion="last test: función con retorno, llamada y uso del resultado",
        esperado="ACEPTAR"
    )
    
    print("\n" + "="*60)
    print("FIN DEL TEST-PLAN")
    print("="*60)
    
    #parser.parse(data)
    #if hubo_error:
    #    print("⚠️ El programa tiene errores de sintaxis")
    #else:
    #    print("✅ Análisis terminado correctamente")