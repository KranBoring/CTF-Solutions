import os, hashlib, base64
from flask import Flask, request, render_template, session, redirect, url_for, abort

def read_secret(path):
    try:
        with open(path, 'rb') as f:
            return f.read().strip()
    except FileNotFoundError:
        abort(500, description=f"Secret file not found: {path}")

SECRET_DIR = os.getenv("SECRET_DIR", os.path.join(os.path.dirname(__file__), "secret"))
PW_PATH    = os.getenv("PW_PATH",    os.path.join(SECRET_DIR, "pw.txt"))
FLAG_PATH  = os.getenv("FLAG_PATH",  os.path.join(SECRET_DIR, "flag.txt"))

APP_SECRET = os.getenv("APP_SECRET") or os.urandom(32)

app = Flask(__name__, template_folder="templates")
app.secret_key = APP_SECRET

PASSWORD = read_secret(PW_PATH).decode("utf-8", "ignore")
FLAG     = read_secret(FLAG_PATH)   # raw bytes

PUBLIC_HASH = hashlib.md5(PASSWORD.encode()).hexdigest()

def xor_bytes(a: bytes, b: bytes) -> bytes:
    # XOR a with b repeated cyclically to cover len(a)
    out = bytearray(len(a))
    blen = len(b)
    for i in range(len(a)):
        out[i] = a[i] ^ b[i % blen]
    return bytes(out)

@app.get("/")
def root():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        pw = request.form.get("pw", "")
        if hashlib.md5(pw.encode()).hexdigest() == PUBLIC_HASH:
            session.clear()
            session["authed"] = True
            return redirect(url_for("dashboard"))
        return render_template("login.html", hash_value=PUBLIC_HASH, error="Wrong password")
    return render_template("login.html", hash_value=PUBLIC_HASH, error=None)

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if not session.get("authed"):
        return redirect(url_for("login"))

    output_b64 = None
    pt_input = None
    error = None

    if request.method == "POST":
        pt_input = request.form.get("pt", "")
        try:
            # treat input as UTF-8 text; convert to bytes
            pt_bytes = pt_input.encode('utf-8')
            ct = xor_bytes(pt_bytes, FLAG)
            output_b64 = base64.b64encode(ct).decode('ascii')
        except Exception as e:
            error = "Error processing input."
    return render_template("dashboard_xor.html", output_b64=output_b64, pt_input=pt_input, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
