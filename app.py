from flask import Flask, render_template, request, jsonify
from backend.compiler import tokenizer, syntactic, analyzer, triplos, enhancer, emitter
import time

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/compile", methods=["POST"])
def compile_program():
    data = request.get_json()
    source = data.get("source", "")

    start = time.perf_counter()

    try:
        tokens = tokenizer.scan(source)
        tree = syntactic.build_tree(tokens)
        analyzer.check(tree)
        raw = triplos.generate(tree)
        opt = enhancer.optimize(raw)
        code = emitter.emit(opt)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

    return jsonify({
        "status": "ok",
        "ast": tree.dump(),
        "ir_triples": raw,
        "optimized_triples": opt,
        "generated_code": code
    })

if __name__ == "__main__":
    app.run(debug=True)
