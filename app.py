from flask import Flask, request, jsonify, render_template

from lexer import lexer, lexical_errors
import syntax
from syntax import parser

app = Flask(__name__, template_folder="./templates/")


def reset_analyzer_state():
    lexer.lineno = 1
    lexical_errors.clear()
    syntax.errores.clear()
    syntax.semantic_errors.clear()
    syntax.symbol_table.clear()
    if hasattr(syntax, "constants_set"):
        syntax.constants_set.clear()


def tokenize(code):
    lexer.input(code)
    lexer.lineno = 1
    result = []
    while True:
        tok = lexer.token()
        if not tok:
            break
        result.append({
            "type": tok.type,
            "value": str(tok.value),
            "line": tok.lineno,
            "pos": tok.lexpos,
        })
    return result


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(force=True) or {}
    code = data.get("code", "")

    if not code.strip():
        return jsonify({"error": "El código está vacío."}), 400

    reset_analyzer_state()

    try:
        tokens_found = tokenize(code)
    except Exception as exc:
        tokens_found = []
        lexical_errors.append(f"Excepción durante el análisis léxico: {exc}")

    lex_error_messages = list(lexical_errors)

    reset_analyzer_state()
    parse_exception = None
    try:
        lexer.lineno = 1
        parser.parse(code, lexer=lexer)
    except Exception as exc:
        parse_exception = str(exc)

    syntax_errors = list(syntax.errores)
    if parse_exception:
        syntax_errors.append(f"Excepción durante el parseo: {parse_exception}")

    response = {
        "tokens": tokens_found,
        "lexical_errors": lex_error_messages,
        "syntax_errors": syntax_errors,
        "semantic_errors": list(syntax.semantic_errors),
        "symbol_table": dict(syntax.symbol_table),
    }
    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True, port=5000, use_reloader=False)
