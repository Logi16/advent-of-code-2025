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
            str_num = str(num)
            first_half = str_num[: len(str_num) // 2 + len(str_num) % 2]
            second_half = str_num[len(str_num) // 2 + len(str_num) % 2 :]
            if first_half == second_half:
                answer += int(num)
    return answer


if __name__ == "__main__":
    print(main(data_read()))
