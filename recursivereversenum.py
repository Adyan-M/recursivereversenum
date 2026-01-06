def recursive_reverse_num(n, new_reversed_num = 0):
    if n == 0:
        return new_reversed_num
    last_digit = n % 10 
    new_reversed_num = new_reversed_num*10+last_digit
    return recursive_reverse_num(n//10, new_reversed_num)

num = int(input("Enter an integer"))
print(recursive_reverse_num(num))
