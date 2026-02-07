import turtle
import math


def draw_egg(t, cx, cy, width, height, color):
	"""Draw an egg-like oval centered at (cx, cy)."""
	t.penup()
	steps = 80
	t.fillcolor(color)
	t.begin_fill()
	for i in range(steps + 1):
		theta = 2 * math.pi * i / steps
		# make the top slightly more pointed to feel egg-like
		rx = width * (1 - 0.15 * math.sin(theta))
		ry = height
		x = cx + rx * math.cos(theta)
		y = cy + ry * math.sin(theta)
		if i == 0:
			t.goto(x, y)
			t.pendown()
		else:
			t.goto(x, y)
	t.end_fill()
	t.penup()


def draw_stick(t, x1, y1, x2, y2, thickness=12, color="saddlebrown"):
	"""Draw a rectangular stick between two points (x1,y1) and (x2,y2)."""
	# compute perpendicular vector for thickness
	dx = x2 - x1
	dy = y2 - y1
	dist = math.hypot(dx, dy)
	if dist == 0:
		return
	ux = dx / dist
	uy = dy / dist
	# perpendicular
	px = -uy
	py = ux
	ox = px * (thickness / 2)
	oy = py * (thickness / 2)

	corners = [
		(x1 + ox, y1 + oy),
		(x2 + ox, y2 + oy),
		(x2 - ox, y2 - oy),
		(x1 - ox, y1 - oy),
	]

	t.penup()
	t.fillcolor(color)
	t.begin_fill()
	t.goto(corners[0])
	t.pendown()
	for (x, y) in corners[1:]:
		t.goto(x, y)
	t.goto(corners[0])
	t.end_fill()
	t.penup()


def main():
	screen = turtle.Screen()
	screen.setup(600, 400)
	screen.title("Два яйца и палка")
	screen.bgcolor("lightyellow")

	t = turtle.Turtle()
	t.hideturtle()
	t.speed(0)

	# positions for eggs
	left_center = (-120, 0)
	right_center = (120, 0)

	# draw left egg
	draw_egg(t, left_center[0], left_center[1], width=60, height=90, color="white")
	# draw right egg
	draw_egg(t, right_center[0], right_center[1], width=60, height=90, color="white")

	# slight shading on eggs
	t.goto(left_center[0] - 10, left_center[1] + 30)
	t.dot(14, "#f0f0f0")
	t.goto(right_center[0] - 10, right_center[1] + 30)
	t.dot(14, "#f0f0f0")

	# draw a stick between the eggs (from right side of left egg to left side of right egg)
	stick_start = (left_center[0] + 50, left_center[1] - 10)
	stick_end = (right_center[0] - 50, right_center[1] - 10)
	draw_stick(t, stick_start[0], stick_start[1], stick_end[0], stick_end[1], thickness=20)

	# outline eggs for clarity
	t.pensize(2)
	t.pencolor("#dddde0")
	t.speed(3)
	for cx, cy in (left_center, right_center):
		t.penup()
		t.goto(cx + 60, cy)
		t.pendown()
		t.setheading(0)
		t.circle(60, 360)
		t.penup()

	t.hideturtle()
	turtle.done()


if __name__ == "__main__":
	main()

