from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hospital.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Patient Table
class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    age = db.Column(db.Integer)
    disease = db.Column(db.String(100))
# Doctor Table
class Doctor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    specialization = db.Column(db.String(100))
# Appointment Table
class Appointment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(100))
    doctor_name = db.Column(db.String(100))
    appointment_date = db.Column(db.String(100))
# Billing Table
class Billing(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(100))
    amount = db.Column(db.Integer)
    payment_status = db.Column(db.String(50))
# Home Page
@app.route('/')
def home():
    patients = Patient.query.all()
    doctors = Doctor.query.all()
    appointments = Appointment.query.all()
    bills = Billing.query.all()
    return render_template(
    'index.html',
    patients=patients,
    doctors=doctors,
    appointments=appointments,
    bills=bills
    )

# Add Patient
@app.route('/add', methods=['POST'])
def add_patient():
    name = request.form['name']
    age = request.form['age']
    disease = request.form['disease']

    new_patient = Patient(name=name, age=age, disease=disease)

    db.session.add(new_patient)
    db.session.commit()

    return redirect('/')
# Add Doctor
@app.route('/add_doctor', methods=['POST'])
def add_doctor():

    name = request.form['name']
    specialization = request.form['specialization']

    new_doctor = Doctor(
        name=name,
        specialization=specialization
    )

    db.session.add(new_doctor)
    db.session.commit()

    return redirect('/')
# Add Appointment
@app.route('/add_appointment', methods=['POST'])
def add_appointment():

    patient_name = request.form['patient_name']
    doctor_name = request.form['doctor_name']
    appointment_date = request.form['appointment_date']

    new_appointment = Appointment(
        patient_name=patient_name,
        doctor_name=doctor_name,
        appointment_date=appointment_date
    )

    db.session.add(new_appointment)
    db.session.commit()

    return redirect('/')
# Add Billing
@app.route('/add_bill', methods=['POST'])
def add_bill():

    patient_name = request.form['patient_name']
    amount = request.form['amount']
    payment_status = request.form['payment_status']

    new_bill = Billing(
        patient_name=patient_name,
        amount=amount,
        payment_status=payment_status
    )

    db.session.add(new_bill)
    db.session.commit()

    return redirect('/')
# Delete Patient
@app.route('/delete/<int:id>')
def delete_patient(id):

    patient = Patient.query.get(id)

    db.session.delete(patient)
    db.session.commit()

    return redirect('/')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)