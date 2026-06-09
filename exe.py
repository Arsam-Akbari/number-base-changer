from number_base_changer import binary_to_decimal, decimal_to_binary, decimal_to_hexadecimal, hexadecimal_to_decimal


print('hello\nhere is number base changer')
print('-----------------------')
print('''1 -> decimal to binary
2 -> binary to decimal
3 -> decimal to hexadecimal
4 -> hexadecimal to decimal
5 -> binary to hexadecimal
end -> close the application''')
print('-----------------------')
user_input = input('what do you want : ')

while user_input.lower() != 'end':
    match user_input:
        case '1':
            print(f'output is : {decimal_to_binary(input("write decimal number : "))}')
        case '2':
            print(f'output is : {binary_to_decimal(input("write binary number : "))}')
        case '3':
            print(f'output is {decimal_to_hexadecimal(input("write decimal number : "))}')
        case '4':
            print(f'output is {hexadecimal_to_decimal(input("write hexadecimal number : "))}')
        case '5':
            print(f'output is : {decimal_to_hexadecimal(binary_to_decimal(input("write binary number : ")))}')
        case '6':
            print(f'output is : {decimal_to_binary(hexadecimal_to_decimal(input("write hexadecimal number : ")))}')
            
    user_input = input('-----------------------\nwhat do you want : ')