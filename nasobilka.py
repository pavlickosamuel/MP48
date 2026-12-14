import random
fw = open('nasobilka_vystup.txt', 'w')
m = []
m2 = []
vysl = []
for i in range(10):
    m.append(random.randint(0, 10))
    m2.append(random.randint(0, 10))
    vysl.append(m[i] * m2[i])

body = 0
fronta = list(range(10))
chybne = []
while len(fronta) > 0:
    i = fronta.pop(0)
    print(m[i], " * ", m2[i])
    try:
        odpoved = int(input())
    except ValueError:
        odpoved = -1
    if odpoved == vysl[i]:
        if i not in chybne:
            body += 1
    else:
        chybne.append(i)
        fronta.append(i)
print(body)

for g in range(len(m)):
    fw.write(str(m[g]) + " * " + str(m2[g]) + "\n")

fw.close()