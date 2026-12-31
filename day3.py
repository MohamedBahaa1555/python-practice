def sum_numbers(path:str):
    sum = 0
    with open(path,"r",encoding="utf-8") as file:
        for line in file:
            try:
                number = float(line.strip())
                sum += number

            except ValueError :
                pass


    return sum


print(sum_numbers(r"C:\Users\mexom\Desktop\python-practice\day3_numbers.txt"))