"""
ENHANCER - Optimización de Código Intermedio
===========================================
Este módulo aplica técnicas avanzadas de optimización
al código intermedio (triplos).

Optimizaciones implementadas:
    - Constant Folding (evaluación en compile-time)
    - Copy Propagation (propagación de copias)
    - Dead Code Elimination (eliminación de código muerto)
    - Eliminación de operaciones redundantes

Funciones principales:
    - optimize(triples): Aplica una secuencia de optimizaciones
"""

def optimize(triples):
    """Aplica múltiples pasadas de optimización"""
    
    optimized = constant_folding(triples)
    
    optimized = copy_propagation(optimized)
    
    optimized = dead_code_elimination(optimized)
    
    optimized = remove_redundant(optimized)
    
    return optimized


def constant_folding(triples):
    """Evalúa operaciones con constantes en tiempo de compilación"""
    result = []
    constants = {}
    
    for op, a, b, res in triples:
        
        a_val = constants.get(a, a)
        b_val = constants.get(b, b)
        
        
        if op in ["+", "-", "*", "/"] and isinstance(a_val, (int, float)) and isinstance(b_val, (int, float)):
            try:
                if op == "+":
                    const_val = a_val + b_val
                elif op == "-":
                    const_val = a_val - b_val
                elif op == "*":
                    const_val = a_val * b_val
                elif op == "/":
                    if b_val != 0:
                        const_val = a_val // b_val
                    else:
                        raise ValueError("División por cero")
                
                
                constants[res] = const_val
                result.append(("const", const_val, None, res))
                continue
            except:
                pass
        
        
        result.append((op, a_val, b_val, res))
        
        
        if op == "store" and isinstance(a_val, (int, float)):
            constants[res] = a_val
        elif op == "const":
            constants[res] = a_val
    
    return result


def copy_propagation(triples):
    """Propaga copias para eliminar temporales innecesarios"""
    result = []
    copies = {}  # Mapea temporales a sus valores
    
    for op, a, b, res in triples:
        
        if op == "copy":
            copies[res] = a
            continue
        
        
        if a in copies:
            a = copies[a]
        if b in copies:
            b = copies[b]
        
        result.append((op, a, b, res))
    
    return result


def dead_code_elimination(triples):
    """Elimina código muerto (variables no usadas)"""
    
    used_vars = set()
    
    
    if triples:
        _, _, _, last_res = triples[-1]
        used_vars.add(last_res)
    
    
    for i in range(len(triples) - 1, -1, -1):
        op, a, b, res = triples[i]
        
        if res in used_vars:
            if isinstance(a, str):
                used_vars.add(a)
            if isinstance(b, str):
                used_vars.add(b)
    
    result = []
    for op, a, b, res in triples:
        if res in used_vars or op == "store":
            result.append((op, a, b, res))
    
    return result


def remove_redundant(triples):
    """Elimina instrucciones redundantes"""
    result = []
    seen = {}  # Mapea operaciones idénticas a su resultado
    
    for op, a, b, res in triples:
        
        if op == "store" and a == res:
            continue
        
        
        if op == "+" and b == 0:
            result.append(("copy", a, None, res))
            continue
        if op == "+" and a == 0:
            result.append(("copy", b, None, res))
            continue
        if op == "-" and b == 0:
            result.append(("copy", a, None, res))
            continue
        if op == "*" and (a == 1 or b == 1):
            result.append(("copy", a if b == 1 else b, None, res))
            continue
        if op == "*" and (a == 0 or b == 0):
            result.append(("const", 0, None, res))
            continue
        if op == "/" and b == 1:
            result.append(("copy", a, None, res))
            continue
        
        
        key = (op, a, b)
        if key in seen:
            
            result.append(("copy", seen[key], None, res))
        else:
            seen[key] = res
            result.append((op, a, b, res))
    
    return result
