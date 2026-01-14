def p(d):
    x = 0
    for i in d:
        x = x + i
    return x / len(d)

def p2(d):
    x = 0
    y = d[0]
    for i in d:
        if i > y:
            y = i
        if i < x or x == 0:
            x = i
    return x, y

def c(d):
    temp = 0
    for i in d:
        if i >= 90:
            temp = temp + 1
    return temp

def c2(d):
    temp = 0
    for i in d:
        if i >= 80 and i < 90:
            temp = temp + 1
    return temp

def c3(d):
    temp = 0
    for i in d:
        if i >= 70 and i < 80:
            temp = temp + 1
    return temp

def c4(d):
    temp = 0
    for i in d:
        if i >= 60 and i < 70:
            temp = temp + 1
    return temp

def c5(d):
    temp = 0
    for i in d:
        if i < 60:
            temp = temp + 1
    return temp

def pr(data1):
    print("=" * 50)
    print("Student Grade Report")
    print("=" * 50)
    print("")

    for s in data1:
        print("Student: " + s["name"])
        print("Grades: " + str(s["grades"]))

        x = p(s["grades"])
        print("Average: " + str(x))

        if x >= 90:
            print("Letter Grade: A")
        elif x >= 80:
            print("Letter Grade: B")
        elif x >= 70:
            print("Letter Grade: C")
        elif x >= 60:
            print("Letter Grade: D")
        else:
            print("Letter Grade: F")
        print("")

    print("=" * 50)
    print("Class Statistics")
    print("=" * 50)

    all = []
    for s in data1:
        for g in s["grades"]:
            all.append(g)

    avg = p(all)
    print("Class Average: " + str(avg))

    mn, mx = p2(all)
    print("Lowest Grade: " + str(mn))
    print("Highest Grade: " + str(mx))

    print("")
    print("Grade Distribution:")
    a = c(all)
    b = c2(all)
    c_count = c3(all)
    d = c4(all)
    f = c5(all)

    print("A (90-100): " + str(a) + " students")
    print("B (80-89): " + str(b) + " students")
    print("C (70-79): " + str(c_count) + " students")
    print("D (60-69): " + str(d) + " students")
    print("F (0-59): " + str(f) + " students")

    t = len(all)
    print("")
    print("Percentage Distribution:")
    print("A: " + str(round(a/t*100, 1)) + "%")
    print("B: " + str(round(b/t*100, 1)) + "%")
    print("C: " + str(round(c_count/t*100, 1)) + "%")
    print("D: " + str(round(d/t*100, 1)) + "%")
    print("F: " + str(round(f/t*100, 1)) + "%")

data1 = [
    {"name": "Alice Johnson", "grades": [95, 87, 92, 88, 90]},
    {"name": "Bob Smith", "grades": [78, 82, 75, 80, 79]},
    {"name": "Charlie Brown", "grades": [65, 70, 68, 72, 69]},
    {"name": "Diana Prince", "grades": [92, 95, 88, 91, 94]},
    {"name": "Eve Wilson", "grades": [55, 58, 62, 60, 59]},
]

pr(data1)
