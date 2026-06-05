# Exam Timetable Generator using Greedy Algorithm

subjects = ["Maths", "Java", "DSA", "OS", "Python"]

conflicts = {
    "Maths": ["Java", "DSA"],
    "Java": ["Maths", "OS"],
    "DSA": ["Maths", "Python"],
    "OS": ["Java", "Python"],
    "Python": ["DSA", "OS"]
}

timetable = {}

# Sort subjects by number of conflicts
subjects.sort(key=lambda subject: len(conflicts[subject]), reverse=True)

# Assign time slots
for subject in subjects:
    used_slots = set()

    for conflict_subject in conflicts[subject]:
        if conflict_subject in timetable:
            used_slots.add(timetable[conflict_subject])

    slot = 1
    while slot in used_slots:
        slot += 1

    timetable[subject] = slot

# Display timetable
print("\nExam Timetable Generated Using Greedy Algorithm\n")

for subject, slot in timetable.items():
    print(subject, "-> Slot", slot)

print("\nFinal Timetable Slot Wise:")

max_slot = max(timetable.values())

for slot in range(1, max_slot + 1):
    print("\nSlot", slot, ":")
    for subject, assigned_slot in timetable.items():
        if assigned_slot == slot:
            print(" -", subject)