import math

def calculate_orb_intercept(o, a, c, r):
    a_rad = a * math.pi / 180
    direction = (math.cos(a_rad), math.sin(a_rad))
    l = (c[0] - o[0], c[1] - o[1])
    tc = l[0] * direction[0] + l[1] * direction[1]
    d = math.sqrt(l[0] ** 2 + l[1] ** 2 - tc ** 2)
    tc1 = math.sqrt(r ** 2 - d ** 2)
    return (o[0] + direction[0]*(tc - tc1), o[1] + direction[1]*(tc - tc1))
 
def calculate_orb_intercept_angle(o, a, c, r, p1):
    normal = (c[1] - p1[1], p1[0] - c[0])  # perpendicular to p1 - c
    p = (p1[0] - o[0], p1[1] - o[1])
    mag_normal = math.sqrt(normal[0] ** 2 + normal[1] ** 2)
    mag_p = math.sqrt(p[0] ** 2 + p[1] ** 2)
    dot_product = ((p1[0] - o[0]) * normal[0]) + ((p1[1] - o[1]) * normal[1])
    return math.pi - math.acos(dot_product / (mag_normal * mag_p))

def calculate_ray_crossed_coord(xCoord, origin, a):
    x = math.cos(a)
    d = (xCoord - origin[0]) / x 
    return (xCoord, origin[1] + d * math.sin(a))


def calculate_ray_crossed_monitor_coord(o, c, r, a, xCoord, n1 = 1, n2 = 1.3):
    p1 = calculate_orb_intercept(o, a, c, r)
    i = math.pi / 2 - calculate_orb_intercept_angle(o, a, c, r, p1)
    i2 = math.asin(math.sin(i) / n2)
    r1_line = ((p1[0] - c[0]) / r, (p1[1] - c[1]) / r)
    x1 = math.pi + math.atan(r1_line[1] / r1_line[0])
    x2 = x1 - (math.pi - 2 * i2)
    p2 = (c[0] + r * math.cos(x2), c[1] + r * math.sin(x2))
    r2_line = ((p2[0] - c[0]) / r, (p2[1] - c[1]) / r)
    refraction_angle =  math.atan(r2_line[1] / r2_line[0]) - i # Assuming directly north is the horizon 
    intercepts_monitor = calculate_ray_crossed_coord(xCoord, p2, refraction_angle)
    return p1, p2, intercepts_monitor

