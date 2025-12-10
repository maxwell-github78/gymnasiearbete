from copy import deepcopy
from lib import interiorChord
import matplotlib.pyplot as mplt
import matplotlib.path as mpath
import matplotlib.patches as mpatches

# Plot settings
COLOURING = True #Render colouring
LIGHTS = True #Render lights
TRIANGULATION = True #Render triangulation
ONEONE = True #Sets the ratio between the x-axis and y-axis to be 1:1

#Represent the polygon as a list of points, where the coordinates are positive integers.
#Scaling and shifting is sufficient to convert signed floating points to positive integers.
#The points must also be ordered in a counter-clockwise fashion.

input_str = "(1,1),(4,0),(6,2),(5,4),(5,2),(4,1),(2,2),(4,2),(4,5),(2,3),(1,4),(0,3)"

polygon = eval("["+input_str+"]")
n = len(polygon)

original = deepcopy(polygon)
original_n = n

chords = []
ears = []
while n > 3:
    for i in range(n):
        i1 = (i + 1) % n
        i2 = (i + 2) % n
        if interiorChord(i, i2, n, polygon):
            chords.append((polygon[i], polygon[i2]))
            ears.append(polygon[i1])
            del polygon[i1]
            n -= 1
            break

print("Triangulation finished")

graph = {}
for i in range(original_n):
    im1 = (i - 1) % original_n
    i1 = (i + 1) % original_n
    graph[original[i]] = [original[im1], original[i1]]
    for c in chords:
        if original[i] in c:
            if original[i] == c[0]:
                graph[original[i]].append(c[1])
            else:
                graph[original[i]].append(c[0])

print("Graph constructed")

colours = ["red", "green", "blue"]
colours_set = set(colours)
colouring = {}
for i in range(n):
    colouring[polygon[i]] = colours[i]

while ears:
    current = ears.pop(-1)
    connections = graph[current]
    non_viable_colours = []
    for connection in connections:
        if connection in colouring:
            non_viable_colours.append(colouring[connection])
    viable_colours = colours_set - set(non_viable_colours)
    colour = list(viable_colours)[0]
    colouring[current] = colour

print("Graph coloured")

count = {"red": 0, "green": 0, "blue": 0}
for colour in colouring.values():
    count[colour] += 1
min_colour = min(count, key=count.get)

lights = []
for vertice in original:
    if colouring[vertice] == min_colour:
        lights.append(vertice)

print("Lights found")

bounds_x = [original[0][0], original[0][0]]
bounds_y = [original[0][1], original[0][1]]
for vertice in original[1:]:
    bounds_x = [min(vertice[0], bounds_x[0]), max(vertice[0], bounds_x[1])]
    bounds_y = [min(vertice[1], bounds_y[0]), max(vertice[1], bounds_y[1])]

if ONEONE:
    bounds_x = (min(bounds_x[0], bounds_y[0])-1, max(bounds_x[1], bounds_y[1])+1)
    bounds_y = bounds_x

# Plotting image
fig, ax = mplt.subplots()
fig.set_figwidth(8)
fig.set_figheight(8)
ax.set_xlim(bounds_x[0], bounds_x[1])
ax.set_ylim(bounds_y[0], bounds_y[1])


path = mpath.Path(original + original[0:1])
patch = mpatches.PathPatch(path, lw=2,facecolor='pink', alpha = 0.5)
ax.add_patch(patch)

if TRIANGULATION:
    for c in chords:
        ax.plot([c[0][0], c[1][0]], [c[0][1], c[1][1]], color='red')
if COLOURING:
    for vertice in original:
        colour = colouring[vertice]
        patch = mpatches.Circle(vertice, 0.1, color=colour)
        ax.add_patch(patch)
if LIGHTS:
    for light in lights:
        colour = colouring[light]
        patch = mpatches.Circle(light, 0.4, color='yellow', alpha = 0.6)
        ax.add_patch(patch)

ax.plot()
mplt.show()

