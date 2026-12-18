import math

# Schematic points, from memory of the general shape of the waggle-dance
# distance relation (duration of waggle run vs. distance to a feeder).
# NOT measured data. Checked against nothing; see README.
pts = [(0.3,1.2),(0.5,1.6),(1,2.0),(2,3.1),(3,3.9),(4,4.8),(6,6.7),(8,8.4),(10,9.9)]

n = len(pts)
mx = sum(x for x,_ in pts)/n
my = sum(y for _,y in pts)/n
b = sum((x-mx)*(y-my) for x,y in pts)/sum((x-mx)**2 for x,_ in pts)
a = my - b*mx
print(f"linear fit: duration_s = {a:.2f} + {b:.2f} * distance_km")
print(f"predicted at 0 km: {a:.2f} s (a linear model says a dance has nonzero length at zero distance)")

W,H = 480,340
L,R,T,B = 55,455,30,285
def X(d): return L+(R-L)*d/11
def Y(s): return B-(B-T)*s/11

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="12">',
       f'<rect width="{W}" height="{H}" fill="#fdfdf8"/>',
       f'<text x="{L}" y="18" font-size="14">Waggle run duration vs. feeder distance (schematic, unchecked)</text>']
# shaded zones where linear assumption is weakest
out.append(f'<rect x="{X(0)}" y="{T}" width="{X(0.5)-X(0)}" height="{B-T}" fill="#f4d6d6" opacity="0.7"/>')
out.append(f'<text x="{X(0)+2}" y="{T+14}" fill="#7a2222">short-range</text>')
out.append(f'<text x="{X(0)+2}" y="{T+27}" fill="#7a2222">floor</text>')
out.append(f'<rect x="{X(8)}" y="{T}" width="{X(11)-X(8)}" height="{B-T}" fill="#d6e4f4" opacity="0.7"/>')
out.append(f'<text x="{X(8)+4}" y="{T+14}" fill="#22407a">long-range</text>')
out.append(f'<text x="{X(8)+4}" y="{T+27}" fill="#22407a">scatter</text>')
# axes
out.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="#333"/>')
out.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{B}" stroke="#333"/>')
for d in range(0,12,2):
    out.append(f'<text x="{X(d)-6}" y="{B+16}">{d}</text>')
for s in range(0,12,2):
    out.append(f'<text x="{L-22}" y="{Y(s)+4}">{s}</text>')
out.append(f'<text x="{(L+R)/2-60}" y="{H-12}">distance to feeder (km, schematic)</text>')
out.append(f'<text x="8" y="{(T+B)/2}" transform="rotate(-90 14 {(T+B)/2})">run duration (s)</text>')
# fitted line
out.append(f'<line x1="{X(0)}" y1="{Y(a)}" x2="{X(11)}" y2="{Y(a+b*11)}" stroke="#555" stroke-dasharray="6 4"/>')
# points
for x,y in pts:
    out.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="#2a6b3a"/>')
out.append(f'<text x="{X(6.5)}" y="{Y(a+b*6.5)-10}" fill="#555">linear fit: {a:.2f} + {b:.2f}·d</text>')
out.append(f'<text x="{L+8}" y="{B-8}" fill="#7a2222" font-size="11">linear model predicts nonzero run at 0 km</text>')
out.append(f'<text x="{L}" y="{H-32}" font-size="11" fill="#444">Points are illustrative placements, not data. Zones mark where a straight line is least trustworthy.</text>')
out.append('</svg>')
emit("waggle-distance-sketch.svg", "\n".join(out))
