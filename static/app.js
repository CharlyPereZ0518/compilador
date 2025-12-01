document.getElementById("btnCompile").addEventListener("click", async () => {
    const source = document.getElementById("codeArea").value;
    if (!source.trim()) {
        document.getElementById("info").textContent = "Advertencia: Editor vacío";
        return;
    }
    const startTime = performance.now();
    const btnCompile = document.getElementById("btnCompile");
    btnCompile.disabled = true;
    btnCompile.textContent = "COMPILANDO...";
    try {
        const response = await fetch("/compile", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({ source })
        });
        const data = await response.json();
        const endTime = performance.now();
        const totalTime = (endTime - startTime).toFixed(2);
        if (data.status === "error") {
            document.getElementById("info").textContent = "Error: " + data.message;
            return;
        }
        const tokenCount = source.split(/[\s:=;()/*+-]/).filter(s => s.trim()).length;
        const astLines = data.ast.split('\n').length;
        const tripleCount = Array.isArray(data.ir_triples) ? data.ir_triples.length : 0;
        const optimizedCount = Array.isArray(data.optimized_triples) ? data.optimized_triples.length : 0;
        const reduction = Math.round((1 - optimizedCount / Math.max(tripleCount, 1)) * 100);
        document.getElementById("tokenCount").textContent = tokenCount;
        document.getElementById("nodeCount").textContent = Math.max(astLines - 1, 0);
        document.getElementById("tripleCount").textContent = optimizedCount;
        document.getElementById("timeMs").textContent = totalTime;
        document.getElementById("ast").textContent = data.ast || "";
        document.getElementById("triples").textContent = formatTriples(data.ir_triples);
        document.getElementById("optTriples").textContent = formatTriples(data.optimized_triples);
        document.getElementById("genCode").textContent = data.generated_code || "";
        const info = "Compilacion exitosa\nTriplos originales: " + tripleCount + "\nTriplos optimizados: " + optimizedCount + "\nReduccion: " + reduction + "%\nTiempo total: " + totalTime + "ms";
        document.getElementById("info").textContent = info;
    } catch (error) {
        document.getElementById("info").textContent = "Error: " + error;
    } finally {
        btnCompile.disabled = false;
        btnCompile.textContent = "COMPILAR";
    }
});

// Función para formatear triplos de manera legible
function formatTriples(triples) {
    if (!Array.isArray(triples) || triples.length === 0) return "[]";
    return triples.map((t, idx) => {
        const [op, a, b, res] = t || [];
        return "[" + idx + "] (" + (op ?? "") + ", " + (a ?? "") + ", " + (b ?? "") + ", " + (res ?? "") + ")";
    }).join('\n');
}
