#This program uses a dictionary to assign codes in each letter on the alphabet

# Step 1: Create the dictionary with letter codes
def encryptor():
    codes = {
    'A': '%', 'a': '9',
    'B': '@', 'b': '#',
    'C': '&', 'c': '!',
    'D': '$', 'd': '*',
    'E': '3', 'e': '1',
    'F': '>', 'f': '<',
    'G': '{', 'g': '}',
    'H': '(', 'h': ')',
    'I': '5', 'i': '2',
    'J': ']', 'j': '\'',
    'K': '|', 'k': ';',
    'L': '+', 'l': '=',
    'M': '?', 'm': '~',
    'N': '^', 'n': '-',
    'O': '0', 'o': '8',
    'P': '6', 'p': '4',
    'Q': '`', 'q': ':',
    'R': '/', 'r': '\\',
    'S': '7', 's': '5',
    'T': '!', 't': '_',
    'U': ']', 'u': '[',
    'V': 'v', 'v': 'V',
    'W': 'w', 'w': 'W',
    'X': 'x', 'x': 'X',
    'Y': 'y', 'y': 'Y',
    'Z': 'z', 'z': 'Z'
    }
    return codes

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
    ']': 'J', '\'': 'j',
    '|': 'K', ';': 'k',
    '+': 'L', '=': 'l',
    '?': 'M', '~': 'm',
    '^': 'N', '-': 'n',
    '0': 'O', '8': 'o',
    '6': 'P', '4': 'p',
    '`': 'Q', ':': 'q',
    '/': 'R', '\\': 'r',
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

def encrypt_message(string_message):
    codes = encryptor()
    enc_message = []
    for token in  string_message:
        for ch in token:
            if ch in codes.keys():
                enc_message.append(codes[ch])
            else:
                enc_message.append(' ')
    enc_message = ''.join(enc_message)

    return enc_message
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
        enc_message = encrypt_message(stripped_content_tokens)
        message = enc_message
    print(f"Your encrypted message is {enc_message}")
    #  Write the message to a file
    with open('encrypted_msg.txt', 'w') as file_msg:
        file_msg.writelines(message)
    with open("encrypted_msg.txt", 'r') as file_msg:
        content_tokens = file_msg.readlines() 
        stripped_content_tokens = [token.rstrip() for token in content_tokens]
        denc_message = dencrypt_message(stripped_content_tokens)
    print(f"Your decrypted message is {denc_message}")
    

  