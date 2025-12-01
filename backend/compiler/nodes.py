# --------------------------------------------------------
# Clases que representan los distintos nodos del AST.
# Mejorado con información semántica y de tipo.
# --------------------------------------------------------

class Node:
    """Nodo base del AST con información semántica"""
    
    def __init__(self):
        self.semantic_value = None
        self.type = None
    
    def repr(self): 
        return self.__class__.__name__

    def dump(self, level=0):
        """Impresión recursiva mejorada del árbol"""
        pad = "  " * level
        info = self._get_info()
        out = f"{pad}{self.repr()}{info}\n"
        for child in getattr(self, "children", []):
            out += child.dump(level+1)
        return out
    
    def _get_info(self):
        """Obtiene información adicional del nodo"""
        if hasattr(self, 'semantic_value') and self.semantic_value is not None:
            return f" [{self.semantic_value}]"
        return ""


class Program(Node):
    """Nodo raíz del programa"""
    def __init__(self, seq):
        super().__init__()
        self.children = seq
        self.type = "program"


class AssignNode(Node):
    """Asignación: variable := expresión"""
    def __init__(self, name, expr):
        super().__init__()
        self.name = name
        self.expr = expr
        self.children = [expr]
        self.type = "assignment"
        self.is_constant = False

    def repr(self):
        return f"Assign({self.name})"
    
    def _get_info(self):
        info = super()._get_info()
        if self.is_constant:
            return f"{info} [const]"
        return info


class BinOp(Node):
    """Operación binaria (+, -, *, /)"""
    def __init__(self, op, left, right):
        super().__init__()
        self.op = op
        self.children = [left, right]
        self.type = "binop"
        self.precedence = self._get_precedence()

    def repr(self):
        return f"Op({self.op})"
    
    def _get_precedence(self):
        """Retorna la precedencia del operador"""
        if self.op in ["*", "/"]:
            return 2
        elif self.op in ["+", "-"]:
            return 1
        return 0


class Number(Node):
    """Número entero"""
    def __init__(self, val):
        super().__init__()
        self.val = int(val)
        self.semantic_value = self.val
        self.type = "int"

    def repr(self):
        return f"Num({self.val})"


class Var(Node):
    """Variable"""
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.type = "var"

    def repr(self):
        return f"Var({self.name})"
