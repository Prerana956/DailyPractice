# Q1. Create Patient class with constructor (5): Patient ID, Name, Fees
# Q2. Create object and display details (5)

# Moderate (25 Marks)
# Q3. Implement Getter and Setter for Fees (5)
# Q4. Calculate Bill using methods (5)
# Q5. Create Hospital container class to store multiple patients (5)
# Q6. Handle invalid fees using Exception Handling (5)
# Q7. Use datetime module to store admission date (5)

# Difficult (15 Marks)
# Q8. Create billing.py module and import it (5)
# Q9. Implement Patient and ICUPatient inheritance and override bill calculation method (5)
# Q10. Create thread for report generation using sleep() and join() (5)
import datetime
import time
import threading
import billing
class patient:
    def __init__(self, p_id, name, fees):
        self.p_id = p_id
        self.name = name
        self.set_fees(fees)
        self.admission = datetime.date.today()

    def get_fees(self):
        return self._fees

    def set_fees(self, value):
        if value < 0:
            raise ValueError("Invalid value")
        self._fees = value  

    def calculate_bill(self):
        return billing.calculate_bill(self.get_fees())

    def display(self):
        print(self.p_id, self.name, self.get_fees(), self.calculate_bill(), self.admission )

class ICUPatient(patient):
    def calculate_bill(self):
        return billing.calculate_bill(self.get_fees()) + 2000 #ICU charges

class hospital:
    def __init__(self,hospital_name):
        self.hospital_name = hospital_name
        self.patient = []
    def add_patient(self, p):
        self.patient.append(p)
    def display_patient(self):
        for p in self.patient:
            p.display()    


def report(h):
    print("generating report")
    time.sleep(2)    
    for i in h.patient:
        print(i.name, i.p_id, i.calculate_bill(), i.get_fees())
    print("Report is ready!")


hos = hospital("dinanth")

p1=patient(101, "prerana", 1000)
p2 =patient(102, "yash", 2000)
p3 = patient(103, "supriya", 2050)

hos.add_patient(p1)
hos.add_patient(p2)
hos.add_patient(p3)


try:
    p4 = patient(104, "saurav" , -200)
    hos.add_patient(p4)
except ValueError as e:
    print("Error:", e)    

hos.display_patient()    


t = threading.Thread(target=report, args=(hos,))
t.start()
t.join()