def NewPlateau():
    P = []
    for i in range(20):
        P.append([])
        for j in range(20):
            P[i].append(0)
    return P

print(NewPlateau())

