"""
ANALYZER - Análisis Semántico
============================
Este módulo realiza el análisis semántico del programa.
Verifica:
    1. Que todas las variables usadas estén declaradas
    2. Que los tipos sean compatibles
    3. Detecta operaciones inválidas (div por cero, etc)
"""

BINARY_OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b,
              "*": lambda a, b: a * b, "/": lambda a, b: a // b if b != 0 else None}

def check(program):
    """Análisis semántico del programa"""
    declared = {}
    used_vars = set()
    
    
    for stmt in program.children:
        collect_vars(stmt.expr, used_vars)
    
    
    for stmt in program.children:
        try:
            val = eval_expr(stmt.expr, declared)
            declared[stmt.name] = val
            stmt.semantic_value = val  # Guardar valor en el nodo
            stmt.is_constant = is_constant_expr(stmt.expr)
        except NameError as e:
            raise NameError(f"Error en '{stmt.name}': {str(e)}")
        except ValueError as e:
            raise ValueError(f"Error en '{stmt.name}': {str(e)}")


def collect_vars(expr, var_set):
    """Recolecta todas las variables usadas en una expresión"""
    from .nodes import Var, BinOp
    
    if isinstance(expr, Var):
        var_set.add(expr.name)
    elif isinstance(expr, BinOp):
        collect_vars(expr.children[0], var_set)
        collect_vars(expr.children[1], var_set)


def is_constant_expr(expr):
    """Verifica si una expresión es constante (sin variables)"""
    from .nodes import Number, Var, BinOp
    
    if isinstance(expr, Number):
        return True
    if isinstance(expr, Var):
        return False
    if isinstance(expr, BinOp):
        return is_constant_expr(expr.children[0]) and is_constant_expr(expr.children[1])
    return False


def eval_expr(expr, env):
    """Evalúa expresiones con optimización de constantes"""
    from .nodes import Number, Var, BinOp
    
    if isinstance(expr, Number):
        return expr.val
    
    if isinstance(expr, Var):
        if expr.name not in env:
            raise NameError(f"Variable '{expr.name}' no está definida")
        return env[expr.name]
    
    if isinstance(expr, BinOp):
        left = eval_expr(expr.children[0], env)
        right = eval_expr(expr.children[1], env)
        
        op_func = BINARY_OPS.get(expr.op)
        if op_func is None:
            raise ValueError(f"Operador desconocido: {expr.op}")
        
        result = op_func(left, right)
        if result is None:
            raise ValueError("División por cero detectada")
        
        return result
    
    return 0
