import csv

class Patient:
    def __init__(self, pid, arrival, category, resource):
        self.pid = pid
        self.arrival = arrival
        self.category = category
        self.resource = resource

    def priority(self):
        priorities = {
            "Critical": 1,
            "High": 2,
            "Medium": 3,
            "Low": 4
        }
        return priorities[self.category]


class Hospital:
    def __init__(self):
        self.available = {
            "Bed": 2,
            "Oxygen": 1,
            "Ventilator": 1
        }

        self.waiting = []
        self.allocated = []
        self.total_used = {}

    def register(self, patient):
        try:
            if patient.category not in ["Critical", "High", "Medium", "Low"]:
                raise ValueError("Invalid urgency category")

            self.waiting.append(patient)
            self.waiting.sort(
                key=lambda p: (p.priority(), p.arrival)
            )

            print("Patient registered:", patient.pid)

            self.allocate()

        except ValueError as e:
            print("Error:", e)

    def allocate(self):
        for patient in self.waiting[:]:
            resource = patient.resource

            if resource not in self.available:
                print("Invalid resource:", resource)
                continue

            if self.available[resource] > 0:
                self.available[resource] -= 1
                self.allocated.append(patient)
                self.waiting.remove(patient)

                self.total_used[resource] = (
                    self.total_used.get(resource, 0) + 1
                )

                print("Resource allocated to:", patient.pid)

            else:
                print("Patient waiting:", patient.pid)

    def release(self, pid):
        for patient in self.allocated:
            if patient.pid == pid:
                self.available[patient.resource] += 1
                self.allocated.remove(patient)

                print("Resource released by:", pid)

                self.allocate()
                return

        print("Patient not found")

    def change_priority(self, pid, category):
        if category not in ["Critical", "High", "Medium", "Low"]:
            print("Invalid urgency category")
            return

        for patient in self.waiting:
            if patient.pid == pid:
                patient.category = category



                self.waiting.sort(
                    key=lambda p: (p.priority(), p.arrival)
                )

                print("Priority updated for:", pid)
                self.allocate()
                return

        print("Patient not found in waiting queue")

    def show_status(self):
        print("\n--- Waiting Queue ---")

        for p in self.waiting:
            print(p.pid, p.category, p.resource)

        print("\n--- Allocated Patients ---")

        for p in self.allocated:
            print(p.pid, p.category, p.resource)

        print("\n--- Available Resources ---")
        print(self.available)

        print("\n--- Resource Utilization ---")
        print(self.total_used)


hospital = Hospital()


hospital.register(Patient("P101", 1, "Critical", "Bed"))
hospital.register(Patient("P102", 2, "High", "Bed"))
hospital.register(Patient("P103", 3, "Medium", "Bed"))
hospital.register(Patient("P104", 4, "Low", "Oxygen"))
hospital.register(Patient("P105", 5, "Critical", "Ventilator"))


hospital.change_priority("P103", "Critical")

hospital.show_status()

hospital.release("P101")

hospital.show_status()