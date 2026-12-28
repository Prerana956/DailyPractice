import re
from billing import calculate_bills

#Validate a patient ID like PAT-2026-1234 using a regular expression. (3)
def is_valid_pid(patient_id):
    pattern = r"PAT-\d{4}-\d{4}"
    return re.fullmatch(pattern,patient_id) is not None

class NoSlotError(Exception):
    pass

class Doctor:
    def __init__(self,name,slots):
        self.name = name
        self.__slots = slots

    def book(self):
            if self.__slots == 0:
                raise NoSlotError("no slots left")
            self.__slots -= 1

    def cancel(self):
            self.__slots += 1

Doctor = Doctor("dr.sharma",4)

try:
    patient_id = input("enter patient id:")
    if not is_valid_pid(patient_id):
        raise ValueError("invalid input id")

    charges = float(input("consulatation charges:"))
    total = calculate_bills(charges)
    Doctor.book()

except NoSlotError as e:
    print("sorry",e)
except ValueError as e:
    print("input",e)
else:
    print("booked with:",Doctor.name)
    print("total bill:",total)
finally:
    print("thank you for coming to hospital!")