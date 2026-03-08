def get_input(prompt):

    value = input(prompt).strip()

    while not value:
        print("Input cannot be empty")
        value = input(prompt)

    return value


def get_float(prompt):

    while True:

        try:
            return float(input(prompt))

        except ValueError:
            print("Invalid number")