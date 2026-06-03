#This program demontrar
#This program demonstrates different features of dictionaries
def dictionary():
    #Creating new dictionary
    phone_book = {'Mark':'0768345267','Martin':'0789769800','Mary':'0743256781','Jane':'0751345221','Tom':'0769457345'}
    print(f"Our phone book is: {phone_book}")
    Mark_phone = phone_book['Mark']
    print(f"Mark's phone number is: {Mark_phone}")
    Tom_phone = phone_book['Tom']
    print(f"Tom's phone number is: {Tom_phone}")
    #Testing for existance of a key in dictionary
    if 'Jane' in phone_book:
        try:
            Jane_phone = phone_book['jane']
            print(f"Jane's phone number is: {Jane_phone}")
        except Exception as error:
            print("error")
    else:
        print("Key not found")
    #Adding new item in a dictionary
    print(f"The current phone book is: {phone_book}")
    phone_book['George'] = '0756411290'
    print(f"The new phone book is: {phone_book}")
    # Deleting value from a dictionary
    del phone_book['Jane']
    print(f"The phone book with Jane deleted is: {phone_book}")
if __name__ == "__main__":
    dictionary()