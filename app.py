from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
import os
from datetime import datetime

app = Flask(__name__)

# Secret key for session management
app.secret_key = os.environ.get("SECRET_KEY", "devkey")

# Database configuration
# Use PostgreSQL in production; fallback to SQLite for local
DATABASE_URL = os.environ.get('DATABASE_URL')
if DATABASE_URL:
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///instance/requests.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Service Request model
class ServiceRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    service = db.Column(db.String(100))
    details = db.Column(db.Text)
    date_submitted = db.Column(db.DateTime, default=datetime.utcnow)
    loan_amount = db.Column(db.Float)
    commitment_fee = db.Column(db.Float)

    def __repr__(self):
        return f"<Request {self.id} - {self.name}>"

# Routes
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/request", methods=["GET", "POST"])
def service_request():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        service = request.form["service"]
        details = request.form["details"]
        loan_amount = float(request.form.get("loan_amount", 0))
        commitment_fee = float(request.form.get("commitment_fee", 0))

        new_request = ServiceRequest(
            name=name, email=email, service=service,
            details=details, loan_amount=loan_amount,
            commitment_fee=commitment_fee
        )
        db.session.add(new_request)
        db.session.commit()

        # Optional: send email (configure environment variables)
        sender_email = os.environ.get("SENDER_EMAIL")
        sender_pass = os.environ.get("SENDER_PASSWORD")
        if sender_email and sender_pass:
            # Implement email sending here
            pass
        else:
            app.logger.warning("Email not sent — SENDER_EMAIL or SENDER_PASSWORD not set.")

        flash("Request submitted successfully!", "success")
        return redirect(url_for("success"))

    return render_template("request.html")

@app.route("/success")
def success():
    return render_template("success.html")

# Initialize the database
@app.before_first_request
def create_tables():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
