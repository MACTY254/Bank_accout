# This program opens an encrypted file and displays its decrypted contents on the screen
def decryptor():
    codes = {
    '%': 'A', '9': 'a',
    '@': 'B', '#': 'b',
    '&': 'C', '!': 'c',
    '$': 'D', '*': 'd',
    '3': 'E', '1': 'e',
    '>': 'F', '<': 'f',
    '{': 'G', '}': 'g',
    '(': 'H', ')': 'h',
    '5': 'I', '2': 'i',
    ']': 'J', '[': 'j',
    '|': 'K', ';': 'k',
    '+': 'L', '=': 'l',
    '?': 'M', '~': 'm',
    '^': 'N', '-': 'n',
    '0': 'O', '8': 'o',
    '6': 'P', '4': 'p',
    '`': 'Q', ':': 'q',
    '/': 'R', '//': 'r',
    '7': 'S', '5': 's',
    '!': 'T', '_': 't',
    ']': 'U', '[': 'u',
    'v': 'V', 'V': 'v',
    'w': 'W', 'W': 'w',
    'x': 'X', 'X': 'x',
    'y': 'Y', 'Y': 'y',
    'z': 'Z', 'Z': 'z'
    }
    return codes

def dencrypt_message(string_message):
    codes = decryptor()
    denc_message = []
    for token in  string_message:
        for ch in token:
            if ch in codes.keys():
                denc_message.append(codes[ch])
            else:
                denc_message.append(' ')
    denc_message = ''.join(denc_message)

    return denc_message

if __name__ == '__main__':
    message = ''
    with open('testfile.txt', 'r') as file_content:
        content_tokens = file_content.readlines()
        stripped_content_tokens = [token.rstrip() for token in content_tokens]
        denc_message = dencrypt_message(stripped_content_tokens)
        message = denc_message
    print(f"Your dencrypted message is {denc_message}")
    #  Write the message to a file
    with open('dencrypted_msg.txt', 'w') as file_msg:
        file_msg.writelines(message)
