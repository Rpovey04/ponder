import turtle
from refraction import *

def draw_line(o, a):
    turtle.left(a)
    turtle.pendown()
    turtle.color(100, 0, 0)
    turtle.forward(800)
    turtle.penup()
    turtle.goto(o)
    turtle.setheading(0)
    turtle.color(0, 0, 0)

def draw_ray(o, c, r, a, xCoord, n1 = 1, n2 = 1.3, col = (0, 0, 255)):
    p1, p2, intercepts_monitor = calculate_ray_crossed_monitor_coord(o, c, r, a, xCoord, n1, n2)

    # print('i:', i * 180 / math.pi, 'i2:', 'r_line', r1_line, 'i2:', i2 * 180 / math.pi, 'x1:', x1 * 180 / math.pi, 'x2:', x2 * 180 / math.pi, 'r2_line:', r2_line, 'refraction_angle', refraction_angle * 180 / math.pi, 'intercepts_monitor', intercepts_monitor)
    print('p1:', p1, 'p2:', p2, 'intercepts_monitor:', intercepts_monitor)
    # draw_line(o, a) 
    turtle.color(col)
    turtle.pendown()
    turtle.goto(p1)
    turtle.goto(p2)
    turtle.goto(intercepts_monitor)
    # turtle.setheading(refraction_angle * 180 / math.pi)
    # turtle.forward(1500)

if __name__ == '__main__':
    # Arguments (will be cli / environment variables)
    origin = (50, 640)
    orb_center = (350, 640)
    orb_radius = 100
    screen_top = (1400, 1180)
    screen_bottom = (1400, 100)

    # Setup window
    turtle.speed(10)
    screen = turtle.Screen()
    screen.setup(1000, 1000)
    screen.colormode(255)
    turtle.setworldcoordinates(-1, -1, 1500, 1500)
    
    # Draw glass ball
    turtle.penup()
    turtle.goto(orb_center[0], orb_center[1] - orb_radius)
    turtle.pendown()
    turtle.circle(orb_radius)
    turtle.penup()

    # Draw screen
    turtle.goto(screen_top)
    turtle.pendown()
    turtle.goto(screen_bottom)
    turtle.penup()

    # Start
    rays = 20
    for i in range(rays):
        turtle.penup()
        turtle.setheading(0)
        # draw_ray(origin, orb_center, orb_radius, screen_top, screen_bottom, i*2, col=colours[i%len(colours)])
        origin = (origin[0], (orb_center[1] + 99) - 198 * (i / rays))
        turtle.goto(origin)
        draw_ray(origin, orb_center, orb_radius, 0, screen_top[0], col=(0, int(256.0 * (i / rays)), 0))       
    pause = input(">")
