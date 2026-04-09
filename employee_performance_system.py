# Employee Performance Evaluation System

import json
import os

FILE_NAME = "employees.json"

class EmployeeSystem:
    def __init__(self):
        self.employees = self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as f:
                return json.load(f)
        return []

    def save_data(self):
        with open(FILE_NAME, "w") as f:
            json.dump(self.employees, f, indent=4)

    def add_employee(self):
        name = input("Enter Employee Name: ")
        emp_id = input("Enter Employee ID: ")
        performance = input("Enter Performance Rating (1-10): ")

        emp = {
            "name": name,
            "id": emp_id,
            "performance": performance
        }

        self.employees.append(emp)
        self.save_data()
        print("✅ Employee added successfully!")

    def view_employees(self):
        if not self.employees:
            print("No employee records found.")
            return

        print("\nEmployee Records:")
        print("-" * 50)
        for i, emp in enumerate(self.employees):
            print(f"{i}. {emp['name']} | ID: {emp['id']} | Rating: {emp['performance']}")
        print("-" * 50)

    def update_performance(self):
        self.view_employees()
        try:
            index = int(input("Enter employee index: "))
            new_rating = input("Enter new performance rating: ")
            self.employees[index]["performance"] = new_rating
            self.save_data()
            print("✅ Performance updated!")
        except:
            print("❌ Invalid input!")

    def delete_employee(self):
        self.view_employees()
        try:
            index = int(input("Enter employee index to delete: "))
            self.employees.pop(index)
            self.save_data()
            print("🗑️ Employee deleted!")
        except:
            print("❌ Invalid input!")


def main():
    system = EmployeeSystem()

    print("=" * 60)
    print(" 🧑‍💼 Employee Performance Evaluation System ")
    print("=" * 60)

    while True:
        print("\nMenu:")
        print("1. Add Employee")
        print("2. View Employees")
        print("3. Update Performance")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == "1":
            system.add_employee()
        elif choice == "2":
            system.view_employees()
        elif choice == "3":
            system.update_performance()
        elif choice == "4":
            system.delete_employee()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
