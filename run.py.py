from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>CampusDocs AI</title>
    </head>
    <body style="font-family:Arial;text-align:center;
                 background:#eef2f7;padding:80px;">
        <h1>CampusDocs AI</h1>
        <h2>Welcome to Student Document Management System</h2>
        <p>Your website is running successfully!</p>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)