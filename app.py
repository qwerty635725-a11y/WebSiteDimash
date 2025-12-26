from flask import Flask, request, jsonify, send_from_directory
import subprocess
import tempfile
import os

app = Flask(__name__, static_folder="static")

@app.route("/")
def home():
    return send_from_directory("static", "index.html")

@app.route("/run", methods=["POST"])
def run_code():
    data = request.json
    lang = data.get("language")
    code = data.get("code")

    try:
        if lang == "python":
            result = subprocess.run(
                ["python3", "-c", code],
                capture_output=True,
                text=True,
                timeout=5
            )
            return jsonify(output=result.stdout + result.stderr)

        elif lang == "cpp":
            with tempfile.TemporaryDirectory() as tmp:
                cpp = os.path.join(tmp, "main.cpp")
                exe = os.path.join(tmp, "a.out")

                with open(cpp, "w") as f:
                    f.write(code)

                compile_proc = subprocess.run(
                    ["g++", cpp, "-o", exe],
                    capture_output=True,
                    text=True
                )

                if compile_proc.returncode != 0:
                    return jsonify(output=compile_proc.stderr)

                run_proc = subprocess.run(
                    [exe],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                return jsonify(output=run_proc.stdout + run_proc.stderr)

        else:
            return jsonify(output="Неподдерживаемый язык")

    except Exception as e:
        return jsonify(output=str(e))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
