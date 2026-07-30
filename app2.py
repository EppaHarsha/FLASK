from flask import Flask,render_template,url_for

app = Flask(__name__,static_folder="assets")

@app.route("/")
def hello():
    #static files=> dynamically generate the url
    print(url_for("static",filename="style.css"))
    return render_template("index.html")

@app.route("/contact")
def contact():
    return "contact"

if __name__ == "__main__":
    app.run(debug=True)