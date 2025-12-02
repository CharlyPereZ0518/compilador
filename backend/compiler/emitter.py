def emit(triples):
    """Convierte triplos optimizados en código Python ejecutable"""
    out = []
    var_map = {}  # Mapea temporales a variables
    
    for op, a, b, res in triples:
        
        if op == "const":
            var_map[res] = str(a)
            out.append(f"{res} = {a}")
            continue
        
        
        if op == "store":
            a_val = var_map.get(a, a)
            out.append(f"{res} = {a_val}")
            continue
        
        
        if op == "copy":
            a_val = var_map.get(a, a)
            var_map[res] = a_val
            out.append(f"{res} = {a_val}")
            continue
        
        
        if op in ["+", "-", "*", "/"]:
            a_val = var_map.get(a, a)
            b_val = var_map.get(b, b)
            
            
            if op == "/":
                out.append(f"{res} = {a_val} // {b_val}")
            else:
                out.append(f"{res} = {a_val} {op} {b_val}")
            
            var_map[res] = res
    
    return "\n".join(out)
