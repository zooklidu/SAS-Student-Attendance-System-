
# Global classroom list and simulated time.
classrooms = []
current_time = (10, 40)


def create_roster(*names):
    # Create attendance records for all supplied students.
    roster = {}

    for name in names:
        roster[name] = {
            "checked_in": False,
            "late": False,
            "check_in_time": None,
            "bathroom_visits":[]
        }

    return roster


class Class_schedule:
    def __init__(self, class_name, time, student):
        # Store the classroom information and attendance records.
        self.class_name = class_name
        self.time = time
        self.students = student

    def compare_time(self):
        # Check whether the simulated time is within this class.
        return self.time[0] <= current_time < self.time[1]

    def check_classroom(self, name):
        # Search active classrooms for the student.
        for clas in classrooms:
            if name in clas.students and clas.compare_time():
                return clas.class_name, True

        # No active classroom was found for this student.
        return "", False

    def check_in(self, name):
        # Confirm membership and active class time.
        if name in self.students and self.compare_time():

            # Retrieve this student's attendance dictionary.
            student = self.students[name]

            if not student["checked_in"]:
                # Record the student's first check-in.
                student["checked_in"] = True
                student["check_in_time"] = current_time

                # A check-in after the class start is marked late.
                student["late"] = current_time > self.time[0]

                print(name + " has checked into " + self.class_name)

                if student["late"]:
                    print("Status: Late")
                else:
                    print("Status: On time")

                return True

            else:
                print(name + " has already checked in...")
                return False

        # Search other classrooms if check-in is unsuccessful.
        classroom, found = self.check_classroom(name)

        if found:
            print("Your current class is " + classroom)
        else:
            print("No active class found for " + name)

        return False


# Create classrooms using the roster helper.
ElaPmL203 = Class_schedule(
    "ELA",
    [(10, 30), (11, 40)],
    create_roster(
        "eggchan", "wemmbu", "jadenman",
        "minutetech", "codmaster"
    )
)

SciencePmL205 = Class_schedule(
    "Science",
    [(9, 50), (10, 30)],
    create_roster(
        "halastair", "clownpierce", "oathbinder",
        "flamefrags", "lettucek"
    )
)

MathAmM3 = Class_schedule(
    "Math",
    [(11, 40), (12, 30)],
    create_roster("eggchan", "wemmbu", "parrot", "ten")
)


# Register every classroom.
classrooms = [ElaPmL203, SciencePmL205, MathAmM3]

# Select the classroom for testing.
current_class = ElaPmL203


def main():
    while True:
        # Ask which student is checking in.
        name = input("Input student name (q to quit): ").strip().lower()

        if name == "q":
            break

        current_class.check_in(name)


# Start the prototype.
main()
