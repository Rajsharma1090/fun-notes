# Fun Notes — Raj Sharma

A small Flask website interface for your Python file-management program.

## Important: your Python logic is unchanged

- `original_code.py` contains the Python code you supplied, unchanged.
- `app.py` is a separate Flask connection layer. It starts your original program as a subprocess and supplies the answers that the website user entered.
- HTML, CSS and JavaScript are used for the website interface only. JavaScript does not implement create/read/update/delete file operations.

## Run locally

1. Install Python 3.9 or newer.
2. Open a terminal in this `fun_notes` folder.
3. Install Flask:

   ```bash
   python -m pip install -r requirements.txt
   ```

4. Start the website:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

Your files are stored in the `data` folder inside this project.

## Project files

- `original_code.py` — your original code
- `app.py` — Python/Flask connection layer
- `templates/index.html` — website page
- `static/style.css` — design
- `static/app.js` — browser interactions only
- `data/` — files created through Fun Notes

For public deployment, turn off Flask debug mode, use a production WSGI server, and add authentication and appropriate hosting security.
