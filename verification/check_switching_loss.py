from math import sin,cos,pi
x,y=1.,0.
for i in range(3):
    a=(i+2)*pi/6
    u,v=-sin(a),cos(a)
    t=(u*x+v*y)*2/3
    x,y=x-u*t,y-v*t
assert abs(x)<1e-12 and abs(y*y-1/27)<1e-12
print('Three finite filters give zero overlap and survival 1/27')
