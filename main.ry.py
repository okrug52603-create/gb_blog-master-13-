from flask import flask, render_template

app = flask(__name__)

@app.route("")
def index():
    return render_template("index.html")

@app.route("/blog")
def blog():
    return render_template("blog.html")

@app.route("/contacts")
def contacts():
    return render_template("contacts.html")



if __name__ == "__main__":
    app.route()





