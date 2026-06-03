def number_splitter(number):
    number_tokens = number.split('-')
    
    first_token, second_token, third_token = number_tokens

    return first_token, second_token, third_token

def decode_number(token):
    number_mapper = [['A', 'B', 'C'], ['D','E','F'], ['G', 'H', 'I'], ['J', 'K' 'L'], ['M', 'N', 'O'], ['P', 'Q', 'R', 'S'], ['T', 'U', 'V'], ['W', 'X', 'Y', 'Z']]
    generated_num = []
    for i in token:
        if i.isdigit():
            generated_num.append(i)
        else:
            for decode_list in number_mapper:
                if i.upper() in decode_list:
                    generated_num.append(number_mapper.index(decode_list) + 2)
                else:
                    pass
    return generated_num

if __name__ == '__main__':
   number = input("Enter Phone number in the format 555-GET-FOOD: ")

   first_token, second_token, third_token = number_splitter(number)
   
   first_num_set = decode_number(first_token)
   first_num_set = "".join(str(ch) for ch in first_num_set )
   second_num_set = decode_number(second_token)
   second_num_set = "".join(str(ch) for ch in second_num_set)
   third_num_set = decode_number(third_token)
   third_num_set = "".join(str(ch) for ch in third_num_set)
   decoded_number = "-".join([first_num_set, second_num_set, third_num_set])
   print(f"{number} you entered is decoded to {decoded_number}")