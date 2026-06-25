from extensions import db

class Institution(db.Model):
    __tablename__ = "institution"

    id = db.Column(db.Integer, primary_key=True)
    college_name = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(100))
    contact_person = db.Column(db.String(100))
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    institution_type = db.Column(db.String(100))
    student_strength = db.Column(db.Integer)
    program_interest = db.Column(db.String(100))
    lead_source = db.Column(db.String(100))
    lead_status = db.Column(db.String(50))
    @property
    def priority(self):

        if self.student_strength >= 5000:
         return "High"

        elif self.student_strength >= 2000:
           return "Medium"

        else:
           return "Low"
