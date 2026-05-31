bases = {
    "global": {"entero":1000, "flotante":2000},
    "constante": {"entero":3000, "flotante":4000},
    "local": {"entero":5000, "flotante":6000},
    "temporal": {"entero":7000, "flotante":8000}
}

contadores = {
    "global": {"entero":1000, "flotante":2000},
    "constante": {"entero":3000, "flotante":4000},
    "local": {"entero":5000, "flotante":6000},
    "temporal": {"entero":7000, "flotante":8000}
}

tabla_constantes = {} #{valor : dir}

def asignar_direccion(entorno, tipo):
    direccion = contadores[entorno][tipo]
    if direccion >= bases[entorno][tipo]+1000:
        print(f"Error: Memoria llena para {entorno} {tipo}") 
        return None

    contadores[entorno][tipo]+=1
    return direccion

def consultar_constante(valor, tipo):
    if valor in tabla_constantes:
        return tabla_constantes[valor]
    
    dir = asignar_direccion("constante",tipo)
    tabla_constantes[valor] = dir
    return dir

def obtener_conteos():
    cont_lint = contadores["local"]["entero"]-bases["local"]["entero"]
    cont_lflot = contadores["local"]["flotante"]-bases["local"]["flotante"]
    cont_tint = contadores["temporal"]["entero"]-bases["temporal"]["entero"]
    cont_tflot = contadores["temporal"]["flotante"]-bases["temporal"]["flotante"]
    return {"local_entero":cont_lint,"local_flotante":cont_lflot, "temporal_entero":cont_tint,"temporal_flotante":cont_tflot}

def resetear_locales():
    contadores["local"]["entero"]=bases["local"]["entero"]
    contadores["local"]["flotante"]=bases["local"]["flotante"]
    contadores["temporal"]["entero"]=bases["temporal"]["entero"]
    contadores["temporal"]["flotante"]=bases["temporal"]["flotante"]