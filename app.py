from flask import Flask, render_template, make_response

app = Flask(__name__)

@app.route("/")
def home():
    response = make_response(render_template("index.html"))

    # 🔐 CONTENT SECURITY POLICY (CORE SECURITY)
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; "
        "script-src 'self'; "
        "style-src 'self'; "
        "object-src 'none'; "
        "base-uri 'none'; "
        "frame-ancestors 'none';"
    )

    return response

if __name__ == "__main__":
    app.run(debug=True)
