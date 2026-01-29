patients = []

def calculate_discount(age, cost):
    if age >= 60:
        return cost * 0.30
    elif age >= 40:
        return cost * 0.20
    elif age >= 18:
        return cost * 0.10
    else:
        return cost * 0.15

def add_patient():
    pid = len(patients) + 1
    name = input("Name: ").strip()
    age = int(input("Age: "))
    cost = float(input("Treatment Cost: "))

    discount = calculate_discount(age, cost)
    final_bill = cost - discount

    patient = {
        "id": pid,
        "name": name,
        "age": age,
        "cost": cost,
        "discount": discount,
        "final_bill": final_bill
    }

    patients.append(patient)
    print("Patient Added Successfully")

def view_patients():
    if not patients:
        print("No records found")
        return

    for p in patients:
        print(p)

def search_patient():
    pid = int(input("Enter Patient ID: "))
    for p in patients:
        if p["id"] == pid:
            print(p)
            return
    print("Patient not found")

def update_patient():
    pid = int(input("Enter Patient ID to update: "))
    for p in patients:
        if p["id"] == pid:
            new_cost = float(input("Enter new treatment cost: "))
            p["cost"] = new_cost
            p["discount"] = calculate_discount(p["age"], new_cost)
            p["final_bill"] = new_cost - p["discount"]
            print("Patient Updated")
            return
    print("Patient not found")

def delete_patient():
    pid = int(input("Enter Patient ID to delete: "))
    for p in patients:
        if p["id"] == pid:
            patients.remove(p)
            print("Patient Deleted")
            return
    print("Patient not found")

def summary_report():
    total = sum(p["final_bill"] for p in patients)
    print("Total Patients:", len(patients))
    print("Total Revenue:", total)

while True:
    print("""
1. Add Patient
2. View Patients
3. Search Patient
4. Update Patient
5. Delete Patient
6. Summary Report
7. Exit
""")

    choice = input("Choice: ")

    if choice == "1":
        add_patient()
    elif choice == "2":
        view_patients()
    elif choice == "3":
        search_patient()
    elif choice == "4":
        update_patient()
    elif choice == "5":
        delete_patient()
    elif choice == "6":
        summary_report()
    elif choice == "7":
        break
    else:
        print("Invalid Choice")
