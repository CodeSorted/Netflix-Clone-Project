from flask import Flask, render_template, redirect,session,request

app = Flask(__name__)

# @app.route("/")
# def home():
#     return render_template("index.html")

@app.route("/",methods=["GET","POST"])
def form():
    if request.method == "POST":
     email = request.form.get("email")
     return render_template("signin.html",mail=email)
    return render_template("index.html")

@app.route("/forgot", methods=['GET'])
def forgot_page():
    return render_template("forgot.html",default_content=render_template("email_reset.html"))

@app.route("/forgot-action", methods=['POST'])
def forgot_action():
    # Check Content-Type to avoid 415
    if request.content_type != 'application/json':
        return "Unsupported Media Type: Expected JSON", 415

    data = request.get_json(silent=True)
    if not data:
        return "Bad Request: No JSON received", 400

    selected = data.get('selected')
    if selected == 'email':
        return render_template("email_reset.html")
    elif selected == 'sms':
        return render_template("sms_reset.html")
    else:
        return "<p>No option selected.</p>"
    
app.run(debug=True)