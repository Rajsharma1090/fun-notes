from pathlib import Path
import re
import subprocess
import sys

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
ORIGINAL_SCRIPT = ROOT / "original_code.py"
DATA_DIR.mkdir(exist_ok=True)

# Only simple filenames are accepted. Files stay inside the project's data folder.
def valid_name(value):
    value = (value or "").strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._ -]{0,79}", value):
        raise ValueError("Use a simple filename (letters, numbers, spaces, dots, _ or -).")
    if value in {".", ".."}:
        raise ValueError("That filename is not allowed.")
    return value

def run_original_program(lines):
    # Run the user's original, unchanged Python program as a subprocess.
    # Its input() and print() continue to work exactly as originally written.
    completed = subprocess.run(
        [sys.executable, str(ORIGINAL_SCRIPT)],
        input="\n".join(lines) + "\n",
        text=True,
        capture_output=True,
        cwd=DATA_DIR,
        timeout=10,
    )
    output = (completed.stdout + completed.stderr).strip()
    return output or "The Python program finished without displaying a message."

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/action")
def action():
    try:
        payload = request.get_json(force=True)
        action_name = payload.get("action", "")
        filename = valid_name(payload.get("filename", ""))

        if action_name == "create":
            content = payload.get("content", "")
            if len(content) > 20000:
                return jsonify(ok=False, output="Content is too long (maximum 20,000 characters)."), 400
            if "\n" in content or "\r" in content:
                return jsonify(ok=False, output="For compatibility with your original Python input() code, enter content on one line at a time."), 400
            lines = ["1", filename, content]

        elif action_name == "read":
            lines = ["2", filename]

        elif action_name == "update":
            operation = payload.get("operation", "")
            if operation == "rename":
                new_name = valid_name(payload.get("new_filename", ""))
                lines = ["3", filename, "1", new_name]
            elif operation == "append":
                content = payload.get("content", "")
                if len(content) > 20000:
                    return jsonify(ok=False, output="Content is too long (maximum 20,000 characters)."), 400
                if "\n" in content or "\r" in content:
                    return jsonify(ok=False, output="For compatibility with your original Python input() code, enter content on one line at a time."), 400
                lines = ["3", filename, "2", content]
            elif operation == "overwrite":
                content = payload.get("content", "")
                if len(content) > 20000:
                    return jsonify(ok=False, output="Content is too long (maximum 20,000 characters)."), 400
                if "\n" in content or "\r" in content:
                    return jsonify(ok=False, output="For compatibility with your original Python input() code, enter content on one line at a time."), 400
                lines = ["3", filename, "3", content]
            else:
                return jsonify(ok=False, output="Choose a valid update operation."), 400

        elif action_name == "delete":
            lines = ["4", filename]

        else:
            return jsonify(ok=False, output="Unknown action."), 400

        output = run_original_program(lines)
        return jsonify(ok=True, output=output)
    except ValueError as exc:
        return jsonify(ok=False, output=str(exc)), 400
    except subprocess.TimeoutExpired:
        return jsonify(ok=False, output="The Python program took too long and was stopped."), 408
    except Exception as exc:
        app.logger.exception("Fun Notes request failed")
        return jsonify(ok=False, output=f"Server error: {exc}"), 500

@app.get("/api/files")
def files():
    items = sorted(p.name for p in DATA_DIR.iterdir() if p.is_file())
    return jsonify(files=items)

if __name__ == "__main__":
    app.run(debug=True)
