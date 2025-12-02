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
                pos = (pos + int(line[1::])) % 100  # Modulo to stay in range
            case "L":  # Left subtracts
                pos = (pos - int(line[1::])) % 100  # Modulo to stay in range
        if pos == 0:  # Check
            count += 1
    return count


if __name__ == "__main__":
    print(main(data_read()))
