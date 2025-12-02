import re


# Reading Data
def data_read():
    with open("Day2/Input.txt", "r") as f:
        data = []
        for line in f.readline().strip().split(","):
            data.append(line.split("-"))
        return data


def main(data):
    answer = 0
    for pair in data:
        for num in range(int(pair[0]), int(pair[1])):
            search = re.search("^(\\d+)(\\1)+$", str(num))
            if search:
                answer += num
    return answer


if __name__ == "__main__":
    print(main(data_read()))
