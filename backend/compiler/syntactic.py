"""
PARSER (ANÁLISIS SINTÁCTICO)
============================
Este módulo construye el árbol sintáctico (AST) a partir de los tokens.
Utiliza un parser recursivo descendente que respeta la precedencia de operadores.

Gramática:
    PROGRAM ::= STMT*
    STMT    ::= NAME ASSIGN EXPR END
    EXPR    ::= TERM (('+' | '-') TERM)*
    TERM    ::= FACTOR (('*' | '/') FACTOR)*
    FACTOR  ::= INT | NAME | '(' EXPR ')'

Precedencia de operadores (de mayor a menor):
    1. Paréntesis: ( )
    2. Multiplicación y División: *, /
    3. Suma y Resta: +, -

Funciones:
- build_tree(tokens): Construye el AST desde lista de tokens
"""

from .nodes import *

def build_tree(tokens):
    """
    Construye el árbol sintáctico (AST) desde una lista de tokens.
    
    Args:
        tokens (list): Lista de tuplas (TIPO_TOKEN, VALOR)
    
    Returns:
        Program: Nodo raíz del árbol sintáctico
    
    Raises:
        SyntaxError: Si hay error de sintaxis en el código
    
    Ejemplo:
        >>> tokens = [('NAME', 'x'), ('ASSIGN', ':='), ...]
        >>> ast = build_tree(tokens)
    """
    pos = [0]  # Usar lista para permitir modificación en funciones anidadas
    
    def peek():
        """Obtiene el tipo del token actual sin consumirlo"""
        return tokens[pos[0]][0] if pos[0] < len(tokens) else None
    
    def current_value():
        """Obtiene el valor del token actual"""
        return tokens[pos[0]][1] if pos[0] < len(tokens) else None
    
    def eat(expected):
        """
        Consume un token esperado o lanza error.
        
        Args:
            expected (str): Tipo de token esperado
        
        Raises:
            SyntaxError: Si el token actual no coincide con lo esperado
        """
        if pos[0] < len(tokens) and tokens[pos[0]][0] == expected:
            pos[0] += 1
        else:
            current = tokens[pos[0]] if pos[0] < len(tokens) else "EOF"
            raise SyntaxError(f"Se esperaba {expected}, se obtuvo {current}")
    
    def parse_expr():
        """
        Analiza una expresión (suma y resta).
        EXPR ::= TERM (('+' | '-') TERM)*
        """
        node = parse_term()
        while peek() in ("PLUS", "MINUS"):
            op = current_value()
            eat(peek())
            node = BinOp(op, node, parse_term())
        return node
    
    def parse_term():
        """
        Analiza un término (multiplicación y división).
        TERM ::= FACTOR (('*' | '/') FACTOR)*
        """
        node = parse_factor()
        while peek() in ("STAR", "SLASH"):
            op = current_value()
            eat(peek())
            node = BinOp(op, node, parse_factor())
        return node
    
    def parse_factor():
        """
        Analiza un factor (número, variable o expresión entre paréntesis).
        FACTOR ::= INT | NAME | '(' EXPR ')'
        """
        tk = peek()
        
        if tk == "INT":
            val = current_value()
            eat("INT")
            return Number(val)
        
        if tk == "NAME":
            val = current_value()
            eat("NAME")
            return Var(val)
        
        if tk == "LP":
            eat("LP")
            expr = parse_expr()
            eat("RP")
            return expr
        
        raise SyntaxError(f"Factor inesperado: {tk}")
    
    def parse_stmt():
        """
        Analiza una declaración (asignación).
        STMT ::= NAME ASSIGN EXPR END
        """
        name = current_value()
        eat("NAME")
        eat("ASSIGN")
        expr = parse_expr()
        eat("END")
        return AssignNode(name, expr)
    
    # Construir el programa completo
    stmts = []
    while pos[0] < len(tokens):
        stmts.append(parse_stmt())
    
    return Program(stmts)
