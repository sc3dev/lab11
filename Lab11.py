from matplotlib import pyplot as plt
import os
hs = {}
g = {}
with open("./data/students.txt", "r") as f:
    for i in f.readlines():
        hs[i[3:].strip()] = int(i[:3])
        g[int(i[:3])] = 0

ha = {}
a = {}
p = {}
with open("./data/assignments.txt", "r") as f:
    x = f.readlines()
    n = len(x)
    for i in range(0, n, 3):
        ha[x[i].strip()] = int(x[i+1].strip())
        a[int(x[i+1].strip())] = []
        p[int(x[i+1].strip())] = int(x[i+2])

for fn in os.listdir("./data/submissions/"):
    m = os.fsdecode(fn)
    if m.endswith(".txt"):
        with open(f"./data/submissions/{m}") as f:
            x = [int(i) for i in f.readline().split("|")]
            s = x[0]
            w = x[1]
            e = x[2]
            g[s] += e*p[w]/100
            a[w].append(e)

print("1. Student grade")
print("2. Assignment statistics")
print("3. Assignment graph")
c = input("Enter your selection: ")
if c == "1":
    o = input("What is the student's name: ")
    if o not in hs:
        print("Student not found")
    else:
        print(g[hs[o]])
        print(str(round(g[hs[o]]/10)) + "%")
elif c == "2":
    o = input("What is the assignment name: ")
    if o not in ha:
        print("Assignment not found")
    else:
        w = a[ha[o]]
        print(f"Min: {min(w)}%")
        print(f"Avg: {sum(w)//len(w)}%")
        print(f"Max: {max(w)}%")
elif c == "3":
    o = input("What is the assignment name: ")
    if o not in ha:
        print("Assignment not found")
    else:
        w = a[ha[o]]
        b = [*range(10*(min(w)//10)+5, 10*((max(w)+9)//10)+1, 5)]
        plt.hist(w, b)
        plt.show()
