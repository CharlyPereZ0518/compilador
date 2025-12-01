# --------------------------------------------------------
# emit(triples):
#   Generador de código mejorado que:
#   - Genera código Python eficiente
#   - Evita temporales innecesarios
#   - Optimiza el flujo de datos
# --------------------------------------------------------

def emit(triples):
    """Convierte triplos optimizados en código Python ejecutable"""
    out = []
    var_map = {}  # Mapea temporales a variables
    
    for op, a, b, res in triples:
        
        # Constantes calculadas en tiempo de compilación
        if op == "const":
            var_map[res] = str(a)
            out.append(f"{res} = {a}")
            continue
        
        # Guardado de valor final (asignaciones principales)
        if op == "store":
            a_val = var_map.get(a, a)
            out.append(f"{res} = {a_val}")
            continue
        
        # Copias simplificadas (resultado de optimizaciones)
        if op == "copy":
            a_val = var_map.get(a, a)
            var_map[res] = a_val
            out.append(f"{res} = {a_val}")
            continue
        
        # Operaciones binarias normalizadas
        if op in ["+", "-", "*", "/"]:
            a_val = var_map.get(a, a)
            b_val = var_map.get(b, b)
            
            # Generar la operación
            if op == "/":
                # División entera en Python
                out.append(f"{res} = {a_val} // {b_val}")
            else:
                out.append(f"{res} = {a_val} {op} {b_val}")
            
            var_map[res] = res
    
    return "\n".join(out)
