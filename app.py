from flask import Flask, render_template, request, redirect
from extensions import db
from models import Institution
app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

from models import Institution

@app.route("/", methods=["GET", "POST"])
def add_lead():

    if request.method == "POST":

        lead = Institution(

            college_name=request.form["college_name"],
            location=request.form["location"],
            contact_person=request.form["contact_person"],
            email=request.form["email"],
            phone=request.form["phone"],
            institution_type=request.form["institution_type"],
            student_strength=request.form["student_strength"],
            program_interest=request.form["program_interest"],
            lead_source=request.form["lead_source"],
            lead_status=request.form["lead_status"]

        )

        db.session.add(lead)
        db.session.commit()

        return redirect("/")

    return render_template("add_lead.html")


@app.route("/leads")
def view_leads():

    search = request.args.get("search")

    if search:
        leads = Institution.query.filter(
            Institution.college_name.contains(search)
        ).all()
    else:
        leads = Institution.query.all()

    return render_template(
        "leads.html",
        leads=leads
    )

    
@app.route("/dashboard")
def dashboard():

    total = Institution.query.count()

    active = Institution.query.filter(
        Institution.lead_status != "Closed"
    ).count()

    meetings = Institution.query.filter_by(
        lead_status="Meeting Scheduled"
    ).count()

    closed = Institution.query.filter_by(
        lead_status="Closed"
    ).count()

    return render_template(
        "dashboard.html",
        total=total,
        active=active,
        meetings=meetings,
        closed=closed
    )
    
@app.route("/delete/<int:id>")
def delete(id):

    lead = Institution.query.get_or_404(id)

    db.session.delete(lead)

    db.session.commit()

    return redirect("/leads")
@app.route("/status/<int:id>")
def change_status(id):

    lead = Institution.query.get_or_404(id)

    status = [
        "New Lead",
        "Contacted",
        "Meeting Scheduled",
        "Proposal Sent",
        "Negotiation",
        "Closed"
    ]

    current = status.index(lead.lead_status)

    if current < len(status)-1:
        lead.lead_status = status[current+1]

    db.session.commit()

    return redirect("/leads")

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)
    
