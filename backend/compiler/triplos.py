# --------------------------------------------------------
# generate(program):
#   Generador de código intermedio optimizado con:
#   - Reducción de temporales
#   - Evaluación en árbol (postorden)
#   - Minimización de instrucciones
# --------------------------------------------------------

def generate(program):
    """Genera triplos del programa minimizando temporales"""
    triples = []
    temp_counter = [0]  # Contador de temporales
    
    def new_tmp():
        """Crea un identificador temporal único"""
        temp_counter[0] += 1
        return f"_t{temp_counter[0]}"
    
    def emit_triple(op, a, b, res):
        """Emite un triplo al código intermedio"""
        triples.append((op, a, b, res))
    
    def walk(node):
        """Recorrido postorden del AST minimizando temporales"""
        from .nodes import Number, Var, BinOp, AssignNode
        
        # Números literales: retornar directamente
        if isinstance(node, Number):
            return node.val
        
        # Variables: retornar nombre
        if isinstance(node, Var):
            return node.name
        
        # Operaciones binarias: evaluar recursivamente
        if isinstance(node, BinOp):
            left = walk(node.children[0])
            right = walk(node.children[1])
            tmp = new_tmp()
            emit_triple(node.op, left, right, tmp)
            return tmp
        
        return None
    
    # Procesar cada asignación del programa
    for stmt in program.children:
        val = walk(stmt.expr)
        # Guardar el resultado en la variable destino
        emit_triple("store", val, None, stmt.name)
    
    return triples
