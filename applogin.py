from flask import Flask,render_template,request,jsonify
app = Flask(__name__)


@app.route("/")
def hello():
    # query = request.args.get("q")
    # query1 = request.args.get("y")
    
    # print(query,query1)
    data ={
        "message":"Hello World"
    }
    return jsonify(data),200
@app.route("/home")
def home():
    return render_template("login.html")
@app.route("/login",methods=["GET","POST"])
def login():
    if request.method=="POST":
        print(request.form)
        name=request.form["username"]
        print(request.form["password"])
    return render_template("welcome.html",name=name)

if __name__ == "__main__":
    app.run(debug=True)