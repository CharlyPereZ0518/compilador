"""
TOKENIZER - Análisis Léxico
============================
Este módulo realiza el análisis léxico del código fuente.
Convierte el texto de entrada en una secuencia de tokens.

Funciones:
- scan(text): Escanea el texto y retorna lista de tokens (TIPO, VALOR)

Tokens soportados:
- INT: Números enteros (0-9+)
- NAME: Identificadores (a-z, A-Z, _)
- Operadores: +, -, *, /
- ASSIGN: Asignación :=
- Delimitadores: (, ), ;
- SKIP: Espacios en blanco (ignorados)
"""

import re

TOKEN_SPECS = [
    ("INT",     r"\d+"),               # Números enteros
    ("NAME",    r"[A-Za-z_]\w*"),      # Identificadores
    ("PLUS",    r"\+"),                # Operador suma
    ("MINUS",   r"-"),                 # Operador resta
    ("STAR",    r"\*"),                # Multiplicación
    ("SLASH",   r"/"),                 # División
    ("ASSIGN",  r":="),                # Asignación (:=)
    ("LP",      r"\("),                # Paréntesis izquierdo
    ("RP",      r"\)"),                
    ("END",     r";"),                
    ("SKIP",    r"[ \t]+"),            
]
MASTER = re.compile("|".join(f"(?P<{n}>{p})" for n,p in TOKEN_SPECS))

def scan(text):
    """
    Análisis léxico optimizado.
    
    Args:
        text (str): Código fuente a escanear
    
    Returns:
        list: Lista de tuplas (TIPO_TOKEN, VALOR)
    
    Ejemplo:
        >>> scan("x := 5 + 3;")
        [('NAME', 'x'), ('ASSIGN', ':='), ('INT', '5'), 
         ('PLUS', '+'), ('INT', '3'), ('END', ';')]
    """
    result = []
    
    for match in MASTER.finditer(text):
        kind = match.lastgroup
        if kind != "SKIP":
            result.append((kind, match.group()))
    
    return result
