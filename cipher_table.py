import math

def create_table(text, key):
    n_cols = len(key)
    n_rows = math.ceil(len(text) / n_cols)
    table = [['' for _ in range(n_cols)] for _ in range(n_rows)]
    
    index = 0
    for r in range(n_rows):
        for c in range(n_cols):
            if index < len(text):
                table[r][c] = text[index]
                index += 1
            else:
                table[r][c] = 'X'  # padding
    return table

def encrypt_columnar(text, key):
    table = create_table(text, key)
    # column order depends on the key
    key_order = sorted([(char, i) for i, char in enumerate(key)])
    cipher_text = ''
    for _, col_index in key_order:
        for row in table:
            cipher_text += row[col_index]
    return cipher_text

def decrypt_columnar(cipher_text, key):
    n_cols = len(key)
    n_rows = math.ceil(len(cipher_text) / n_cols)
    table = [['' for _ in range(n_cols)] for _ in range(n_rows)]
    
    key_order = sorted([(char, i) for i, char in enumerate(key)])
    
    index = 0
    for _, col_index in key_order:
        for r in range(n_rows):
            if index < len(cipher_text):
                table[r][col_index] = cipher_text[index]
                index += 1
    
    plain_text = ''
    for r in range(n_rows):
        for c in range(n_cols):
            plain_text += table[r][c]
    return plain_text
