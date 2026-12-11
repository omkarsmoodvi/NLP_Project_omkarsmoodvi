from flask import Flask, render_template, request, jsonify
from nlp.correction_engine import analyze_text

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_text():
    data = request.get_json(silent=True) or {}
    text = data.get("text", "")
    if not isinstance(text, str) or not text.strip():
        return jsonify({"success": False, "message": "Please enter some text."}), 400
    if len(text) > 10000:
        return jsonify({"success": False, "message": "Please keep the text under 10,000 characters."}), 400

    try:
        result = analyze_text(text)
        return jsonify({"success": True, **result})
    except Exception as exc:
        app.logger.exception("Text analysis failed")
        return jsonify({
            "success": False,
            "message": "The text could not be analyzed. Please check the installation and try again."
        }), 500

if __name__ == "__main__":
    app.run(debug=True)
