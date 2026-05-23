from __future__ import annotations

import argparse
import turtle


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(description="Draw a Koch snowflake.")
	parser.add_argument(
		"level",
		nargs="?",
		type=int,
		default=3,
		help="Recursion level for the fractal (default: 3)",
	)
	return parser.parse_args()


def koch_curve(pen: turtle.Turtle, level: int, length: float) -> None:
	if level == 0:
		pen.forward(length)
		return

	third = length / 3.0
	koch_curve(pen, level - 1, third)
	pen.left(60)
	koch_curve(pen, level - 1, third)
	pen.right(120)
	koch_curve(pen, level - 1, third)
	pen.left(60)
	koch_curve(pen, level - 1, third)


def draw_koch_snowflake(level: int, side_length: float = 300.0) -> None:
	if level < 0:
		raise SystemExit("Recursion level must be non-negative.")

	screen = turtle.Screen()
	screen.title(f"Koch Snowflake - level {level}")
	screen.bgcolor("white")

	pen = turtle.Turtle()
	pen.hideturtle()
	pen.speed(0)
	pen.color("#1f4b99")
	pen.penup()
	pen.goto(-side_length / 2, side_length / 3)
	pen.pendown()

	screen.tracer(False)
	for _ in range(3):
		koch_curve(pen, level, side_length)
		pen.right(120)
	screen.tracer(True)
	screen.update()
	turtle.done()


def main() -> None:
	args = parse_args()
	draw_koch_snowflake(args.level)


if __name__ == "__main__":
	main()
