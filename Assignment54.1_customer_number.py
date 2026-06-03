# This program asks the user to enter 10 character digit phone number
def letter_to_number(letter):
    # Convert a single letter to its corresponding phone digit number
    letter = letter.upper()
    if letter in "ABC":
        return "2"
    elif letter in "DEF":
        return "3"
    elif letter in "GHI":
        return "4"
    elif letter in "JKL":
        return "5"
    elif letter in "MNO":
        return "6"
    elif letter in "PQRS":
        return "7"
    elif letter in "TUV":
        return "8"
    elif letter in "WXYZ":
        return "9"
    else:
        return letter
def main():
    phone_number = input("Enter a phone number (e.g 555-GET-FOOD): ")
    #Split phone number using "-" as separator
    parts = phone_number.split("-")
    converted_parts = []
    # Go through each part separately
    for part in parts:
        for ch in part:
            if ch.isdigit():
                converted_parts.append(ch)
            else:
                converted_num = letter_to_number(ch)
                converted_parts.append(converted_num)
    #Join the parts together to make a full number
    numeric_number = "-".join(converted_parts)
    print(f"The numeriic telephone number is: {numeric_number}")
# Call the main function
if __name__ == "__main__":
    main()
    


        
