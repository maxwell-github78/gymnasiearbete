def area2(a, b, c):
    return a[0]*b[1] - a[1]*b[0] + a[1]*c[0] - a[0]*c[1] + b[0]*c[1] - b[1]*c[0] #Computes twice the area, signed +/- ; ccw/cw

def left(a, b, c):
    return area2(a, b, c) > 0

def leftOn(a, b, c):
    return area2(a, b, c) >= 0

def collinear(a, b, c):
    return area2(a, b, c) == 0

def lineSegLineSegProp(a, b, c, d):
    if collinear(a, b, c) or collinear(a, b, d) or collinear(c, d, a) or collinear(c, d, b):
        return False
    return (left(a, b, c) ^ left(a, b, d)) and (left(c, d, a)^ left(c, d, b))

def between(a, b, c): 
    if not collinear(a, b, c):
        return False 
    elif a[0] == b[0]:
        return ((a[0] <= c[0]) and (c[0] <= b[0])) or ((a[0] >= c[0]) and (c[0] >= b[0]))        
    else:
        return ((a[1] <= c[1]) and (c[1] <= b[1])) or ((a[1] >= c[1]) and (c[1] >= b[1]))

def lineSeglineSegImprop(a, b, c, d):
    if lineSegLineSegProp(a, b, c, d):
        return True
    elif between(a, b, c) or between(a, b, d) or between(c, d, a) or between(c, d, b):
        return True
    else:
        return False

def chord(i, j, n, P):
    for k in range(n):
        k1 = (k + 1) % n
        if not(k == i or k == j or k1 == i or k1 == j):
            if lineSeglineSegImprop(P[i], P[j], P[k], P[k1]):
                return False
    return True

def inCone(i, j, n, P):
    i1 = (i + 1) % n
    im1 = (i - 1) % n
    if leftOn(P[im1], P[i], P[i1]):
        return left(P[i], P[j], P[im1]) and left(P[j], P[i], P[i1])
    else:
        return not(leftOn(P[i], P[j], P[i1]) and leftOn(P[j], P[i], P[im1]))

def interiorChord(i, j, n, P):
    return inCone(i, j, n, P) and chord(i, j, n, P)



    


