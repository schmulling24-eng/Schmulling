from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///requests.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class ServiceRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    service = db.Column(db.String(200), nullable=False)
    details = db.Column(db.Text, nullable=False)
    date_submitted = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Request {self.id} - {self.name}>"

# Routes
@app.route("/")
def home():
    return render_template("home.html")

@app.route("/request", methods=["GET", "POST"])
def make_request():
    if request.method == "POST":
        new_request = ServiceRequest(
            name=request.form["name"],
            email=request.form["email"],
            service=request.form["service"],
            details=request.form["details"]
        )
        db.session.add(new_request)
        db.session.commit()
        return redirect("/success")
    return render_template("submit_request.html")

@app.route("/success")
def success():
    return render_template("success.html")

# Simple admin dashboard
@app.route("/admin")
def admin():
    requests = ServiceRequest.query.order_by(ServiceRequest.date_submitted.desc()).all()
    return render_template("admin.html", requests=requests)

if __name__ == "__main__":
    # Create DB tables if they don't exist
    with app.app_context():
        db.create_all()
    app.run(debug=True)
