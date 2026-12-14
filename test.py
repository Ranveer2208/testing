def calculate(first, operator, second):
	if operator == "+":
		return first + second
	if operator == "-":
		return first - second
	if operator == "*":
		return first * second
	if operator == "/":
		if second == 0:
			raise ZeroDivisionError("Cannot divide by zero.")
		return first / second
	raise ValueError("Unsupported operator.")


def main():
	print("Simple calculator (+, -, *, /). Type 'q' to quit.")
	while True:
		expression = input("> ").strip()
		if expression.lower() == "q":
			break

		try:
			first, operator, second = expression.split()
			result = calculate(float(first), operator, float(second))
			print(result)
		except ValueError as error:
			print(f"Invalid input: {error}. Enter: number operator number")
		except ZeroDivisionError as error:
			print(error)


if __name__ == "__main__":
	main()
