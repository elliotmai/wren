import math

# Sunflower-style packing: seed i sits at radius c*sqrt(i) and angle i*golden_angle.
# The golden angle is 360 * (1 - 1/phi), about 137.5077 degrees.
N = 500
c = 5.5
phi = (1 + math.sqrt(5)) / 2
golden = 2 * math.pi * (1 - 1 / phi)
cx = cy = 300

rows = ["i,radius,angle_deg,x,y"]
parts = []
for i in range(N):
    r = c * math.sqrt(i)
    t = i * golden
    x = cx + r * math.cos(t)
    y = cy + r * math.sin(t)
    dot = 1.8 + 2.2 * i / N
    hue = (i * 137.5077) % 360
    parts.append('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="hsl(%.1f,55%%,45%%)"/>' % (x, y, dot, hue))
    rows.append("%d,%.3f,%.3f,%.3f,%.3f" % (i, r, (math.degrees(t) % 360), x, y))

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">'
       '<rect width="600" height="600" fill="#fdfbf5"/>' + "".join(parts) + '</svg>')

emit("phyllotaxis.svg", svg)
emit("phyllotaxis_seeds.csv", "\n".join(rows) + "\n")
print("seeds:", N, "divergence angle (deg):", round(math.degrees(golden), 4))
