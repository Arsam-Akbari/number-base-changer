# user_input == 1
def decimal_to_binary(decimal_number=0):
    try:
        decimal_number = int(decimal_number)

    except:
        print("you must write a number!!!")
        return decimal_to_binary(input("write decimal number : "))
    
    else:
        if decimal_number != 0:
            output = str(decimal_number % 2)
            decimal_number = decimal_number // 2

            while decimal_number > 0:
                output = str(decimal_number % 2) + output
                decimal_number //= 2
                
            return output
            
        else:
            return '0'

# user_input == 2
def binary_to_decimal(binary_number=0):
    try:
        int(binary_number)

    except:
        print('you must write a binary number!!!')
        return binary_to_decimal(input('write binary number : '))
    
    else:
        step = 1
        output = 0
        is_not_zero_or_one = False
        if (binary_number == 0):
            print('0')

        else:
            for i in range(len(binary_number)-1, -1,-1):
                if (binary_number[i] == '0' or binary_number[i] == '1'):
                    output += int(binary_number[i]) * step
                    step *= 2

                else:
                    print('write the binary number, 0 or 1')
                    is_not_zero_or_one = True
                    break

            if is_not_zero_or_one:
                output = binary_to_decimal(input('write binary number : '))
            
    return output

# user_input == 3
def decimal_to_hexadecimal(decimal_number=0):
    try:
        decimal_number = int(decimal_number)

    except:
        print('write the number!!!')
        return decimal_to_hexadecimal(input("write decimal number : "))
    
    else:
        remainder = []
        if decimal_number == 0:
            return '0'
        
        while decimal_number > 0:
            remainder.append(decimal_number % 16)
            decimal_number //= 16
        output = ''

        for i in remainder:
            if i >= 10:
                match i:
                    case 10:
                        output = 'A' + output
                    case 11:
                        output = 'B' + output
                    case 12:
                        output = 'C' + output
                    case 13:
                        output = 'D' + output
                    case 14:
                        output = 'E' + output
                    case 15:
                        output = 'F' + output

            else:
                output = str(i) + output

    return output

# user_input == 4
def hexadecimal_to_decimal(hexadecimal='0'):
    hexadecimal = hexadecimal.upper()
    step = 0
    output = 0
    
    for i in range(len(hexadecimal)-1, -1, -1):
        try:
            output += int(hexadecimal[i]) * (16 ** step)

        except:
            
            # 65 == A and 70 == F
            if (ord(hexadecimal[i]) > 64 and ord(hexadecimal[i]) < 71):
                match hexadecimal[i]:
                    case 'A':
                        output += (16 ** step) * 10
                    case 'B':
                        output += (16 ** step) * 11
                    case 'C':
                        output += (16 ** step) * 12
                    case 'D':
                        output += (16 ** step) * 13
                    case 'E':
                        output += (16 ** step) * 14
                    case 'F':
                        output += (16 ** step) * 15

            else:
                print('you write the number out of hexadecimal range!')
                return hexadecimal_to_decimal(input("write hexadecimal number : "))
            
        finally:
            step += 1

    return output