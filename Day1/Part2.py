# Reading Data
def data_read():
    with open("Day1/Input.txt", "r") as f:
        return f.readlines()


def main(data):
    # Starting variables
    pos = 50
    count = 0

    for line in data:  # Iterating through each line
        line = line.strip("\n")  # Cleaning the newline
        match line[0]:  # Checking first chracter for direction
            case "R":  # Right adds
                pos = pos + int(line[1::])  # New position without modulo
                count += abs(
                    pos // 100
                )  # Check to see how many times it passes 0
                pos = pos % 100  # New position with modulo
            case "L":  # Left subtracts
                if (
                    pos == 0
                ):  # Prevents extra from a passing *and* landing count
                    count -= 1
                pos = pos - int(line[1::])  # New position without modulo
                count += abs(
                    pos // 100
                )  # Check to see how many times it passes 0
                pos = pos % 100  # New position with modulo
                if pos == 0:  # 0 // 100 doesnt give a value so have to check
                    count += 1
    return count


if __name__ == "__main__":
    print(main(data_read()))
