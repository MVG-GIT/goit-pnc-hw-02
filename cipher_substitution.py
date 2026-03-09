def column_order(key):
    key_upper = key.upper()
    return sorted(range(len(key_upper)), key=lambda i: key_upper[i])

def encrypt_permutation(text, key):
    text = text.replace(" ", "").upper()
    n = len(key)
    while len(text) % n != 0:
        text += 'X'  # padding

    rows = [text[i:i+n] for i in range(0, len(text), n)]
    order = column_order(key)
    
    ciphertext = ""
    for col in order:
        for row in rows:
            ciphertext += row[col]
    return ciphertext

def decrypt_permutation(ciphertext, key):
    n = len(key)
    rows_count = len(ciphertext) // n
    order = column_order(key)
    
    # empty matrix
    matrix = [ ['']*n for _ in range(rows_count)]
    
    idx = 0
    for col in order:
        for row in range(rows_count):
            matrix[row][col] = ciphertext[idx]
            idx += 1

    plaintext = "".join("".join(row) for row in matrix)
    return plaintext

# level 2
def double_permutation_encrypt(text, key1, key2):
    first_pass = encrypt_permutation(text, key1)
    second_pass = encrypt_permutation(first_pass, key2)
    return second_pass

def double_permutation_decrypt(ciphertext, key1, key2):
    first_pass = decrypt_permutation(ciphertext, key2)
    second_pass = decrypt_permutation(first_pass, key1)
    return second_pass