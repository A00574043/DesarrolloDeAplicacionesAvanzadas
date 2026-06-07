from memoria import (
    asignar_direccion
)
#cubo semántico
cubo_semantico = {
    "entero" : {
        "entero" : {
            "+" : "entero",
            "-" : "entero",
            "*" : "entero",
            "/" : "flotante",
            ">" : "entero",
            "<" : "entero",
            "!=" : "entero",
            "==" : "entero",
            "=" : "ok"
        },
        "flotante" : {
            "+" : "flotante",
            "-" : "flotante",
            "*" : "flotante",
            "/" : "flotante",
            ">" : "entero",
            "<" : "entero",
            "!=" : "entero",
            "==" : "entero",
            "=" : "error"
        }
    },
    "flotante" : {
        "entero" : {
            "+" : "flotante",
            "-" : "flotante",
            "*" : "flotante",
            "/" : "flotante",
            ">" : "entero",
            "<" : "entero",
            "!=" : "entero",
            "==" : "entero",
            "=" : "ok"
        },
        "flotante" : {
            "+" : "flotante",
            "-" : "flotante",
            "*" : "flotante",
            "/" : "flotante",
            ">" : "entero",
            "<" : "entero",
            "!=" : "entero",
            "==" : "entero",
            "=" : "ok"
        }
    }
}

#Error
hubo_error_semantico = False

#Tabla de variables globales
tabla_global = {}

#Directorio de funciones
directorio_funciones = {}

def consultar_cubo(tipo_izq, tipo_der, operador):
    try:
        resultado = cubo_semantico[tipo_izq][tipo_der][operador]
        return resultado
    except KeyError:
        return "error"
    
# Agregar variable global
def agregar_variable_global(nombre, tipo):
    if nombre in tabla_global:
        registrar_error_semantico(f"variable '{nombre}' ya declarada")
        return False
    dir = asignar_direccion("global",tipo)
    tabla_global[nombre] = {"tipo":tipo, "direccion":dir}
    return True

# Agregar función al directorio
def agregar_funcion(nombre, tipo_retorno):
    if nombre in directorio_funciones:
        registrar_error_semantico(f"función '{nombre}' ya declarada")
        return False
    directorio_funciones[nombre] = {
        "tipo_retorno": tipo_retorno,
        "parametros": [],
        "vars_locales": {},
        "direccion_inicio": None,
        "direccion_retorno": None
    }
    return True

def obtener_tipo_retorno(nombre_funcion):
    if nombre_funcion in directorio_funciones:
        return directorio_funciones[nombre_funcion]["tipo_retorno"]
    else:
        registrar_error_semantico(f"función '{nombre_funcion}' no declarada")
        return None

# Agregar parámetro a una función
def agregar_parametro(nombre_funcion, nombre_param, tipo):
    if nombre_funcion not in directorio_funciones:
        registrar_error_semantico(f"función '{nombre_funcion}' no declarada")
        return False
    if nombre_param in directorio_funciones[nombre_funcion]["vars_locales"]:
        registrar_error_semantico(f"parámetro '{nombre_param}' ya declarado en función '{nombre_funcion}'")
        return False
    dir = asignar_direccion("local",tipo)
    directorio_funciones[nombre_funcion]["parametros"].append({"nombre" : nombre_param, "tipo" : tipo, "direccion": dir})
    directorio_funciones[nombre_funcion]["vars_locales"][nombre_param] = {"tipo":tipo, "direccion":dir}
    return True

# Agregar variable local a una función
def agregar_variable_local(nombre_funcion, nombre_var, tipo):
    if nombre_funcion not in directorio_funciones:
        registrar_error_semantico(f"función '{nombre_funcion}' no declarada")
        return False
    if nombre_var in directorio_funciones[nombre_funcion]["vars_locales"]:
        registrar_error_semantico(f"variable local '{nombre_var}' ya declarada en función '{nombre_funcion}'")
        return False
    dir = asignar_direccion("local",tipo)
    directorio_funciones[nombre_funcion]["vars_locales"][nombre_var] = {"tipo":tipo, "direccion":dir}
    return True

#Obtener tipo de variable
def obtener_tipo_variable(nombre, funcion_actual):
    if funcion_actual and nombre in directorio_funciones [funcion_actual]["vars_locales"]:
        return directorio_funciones[funcion_actual]["vars_locales"][nombre]["tipo"]
    if nombre in tabla_global:
        return tabla_global[nombre]["tipo"]
    else:
        registrar_error_semantico(f"variable '{nombre}' no declarada")
        return None
    
def obtener_direccion_variable(nombre, funcion_actual):
    if funcion_actual and nombre in directorio_funciones [funcion_actual]["vars_locales"]:
        return directorio_funciones[funcion_actual]["vars_locales"][nombre]["direccion"]
    if nombre in tabla_global:
        return tabla_global[nombre]["direccion"]
    else:
        registrar_error_semantico(f"variable '{nombre}' no declarada")
        return None

def registrar_error_semantico(mensaje):
    global hubo_error_semantico
    hubo_error_semantico = True
    print(f"Error semántico: {mensaje}")

def resetear_error_semantico():
    global hubo_error_semantico
    hubo_error_semantico = False

def get_error_semantico():
    return hubo_error_semantico  