import ply.lex as lex

#Palabras reservadas
reservadas = {
    'programa': 'PROGRAMA',
    'inicio': 'INICIO',
    'fin': 'FIN',
    'vars': 'VARS',
    'entero': 'ENTERO',
    'flotante': 'FLOTANTE',
    'escribe': 'ESCRIBE',
    'mientras': 'MIENTRAS',
    'haz': 'HAZ',
    'si': 'SI',
    'sino': 'SINO',
    'nula': 'NULA',
    "regresa": "REGRESA"
}

#Lista de tokens
tokens = (
    #'PROGRAMA',
    'ID',
    'PUNTOYCOMA',
    #'INICIO',
    #'FIN',
    #'VARS',
    'COMA',
    'DOSPUNTOS',
    #'ENTERO',
    #'FLOTANTE',
    'ABRIRLLAVE',
    'CERRARLLAVE',
    'ASIGNACION',
    'ABRIRCORCHETE',
    'CERRARCORCHETE',
    #'ESCRIBE',
    'LETRERO',#
    'ABRIRPARENTESIS',
    'CERRARPARENTESIS',
    #'MIENTRAS',
    #'HAZ',
    #'SI',
    #'SINO',
    'CTE_ENT',
    'CTE_FLOT',
    'MAYORQUE',
    'MENORQUE',
    'DESIGUAL',
    'IGUAL',
    'MAS',
    'MENOS',
    'POR',
    'ENTRE'
    #'NULA'
) + tuple(reservadas.values())

#Expresiones regulares para cada token
#t_PROGRAMA=r'programa'
#t_ID=r'[a-zA-Z][a-zA-Z0-9_]*'
t_PUNTOYCOMA=r';'
#t_INICIO=r'inicio'
#t_FIN=r'fin'
#t_VARS=r'vars'
t_COMA=r','
t_DOSPUNTOS=r':'
#t_ENTERO=r'entero'
#t_FLOTANTE=r'flotante'
t_ABRIRLLAVE=r'\{'
t_CERRARLLAVE=r'\}'
t_ASIGNACION=r'='
t_ABRIRCORCHETE=r'\['
t_CERRARCORCHETE=r'\]'
#t_ESCRIBE=r'escribe'
t_LETRERO=r'\"[^"]*\"'
t_ABRIRPARENTESIS=r'\('
t_CERRARPARENTESIS=r'\)'
#t_MIENTRAS=r'mientras'
#t_HAZ=r'haz'
#t_SI=r'si'
#t_SINO=r'sino'
#t_CTE_ENT=r'[0-9]+'
#t_CTE_FLOT=r'[0-9]+\.[0-9]+'
t_MAYORQUE=r'>'
t_MENORQUE=r'<'
t_DESIGUAL=r'!='
t_IGUAL=r'=='
t_MAS=r'\+'
t_MENOS=r'-'
t_POR=r'\*'
t_ENTRE=r'/'
#t_NULA=r'nula'

#definir ID como una función para verificar si es una palabra reservada
def t_ID(t):
    r'[a-zA-Z][a-zA-Z0-9_]*'
    t.type = reservadas.get(t.value, 'ID') #Verificar si es una palabra reservada
    return t

#Definir CTE_FLOT y CTE_ENT como funciones para establecer el orden
def t_CTE_FLOT(t):
    r'[0-9]+\.[0-9]+'
    t.value = float(t.value)
    return t

def t_CTE_ENT(t):
    r'[0-9]+'
    t.value = int(t.value)
    return t

#Ignorar espacios y tabulaciones
t_ignore = ' \t'

#Definir una función para manejar los saltos de línea
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

#Definir una función para manejar los errores
def t_error(t):
    print(f"Caracter no reconocido '{t.value[0]}' en la línea {t.lexer.lineno}")
    t.lexer.skip(1)


lexer = lex.lex()

# Bloque de prueba (solo se ejecuta si corres este archivo directamente)
if __name__ == '__main__':
    data = "mientras (x != 0) haz { x = x - 1.0; };"
    
    lexer.input(data)
    for tok in lexer:
        print(tok)