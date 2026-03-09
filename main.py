from config import text_example

from cipher_vigenere import encrypt_vigenere, decrypt_vigenere
from cipher_substitution import encrypt_permutation, decrypt_permutation, double_permutation_decrypt, double_permutation_encrypt
from cipher_table import encrypt_columnar, decrypt_columnar
from kasiski import kasiski_examination, kasiski_key_length


def task1():
    print("--- Vigenere")
    key = "CRYPTOGRAPGY"
    encrypted_text = encrypt_vigenere(text_example, key)
    print("Encrypted: ", encrypted_text)
    decrypted_text = decrypt_vigenere(encrypted_text, key)
    print("Decrypted:", decrypted_text)

    print("--- Kasiski")
    distances = kasiski_examination(encrypted_text)
    key_length = kasiski_key_length(distances)
    print("Possible key length: ", key_length)


def task2():
    print("--- Permutation")
    key = "SECRET"
    encrypted_text = encrypt_permutation(text_example, key)
    print("Encrypted: ", encrypted_text)
    decrypted_text = decrypt_permutation(encrypted_text, key)
    print("Dncrypted: ", decrypted_text)

    print("--- Double Permutation")
    key1 = "SECRET"
    key2 = "CRYPTO"
    encrypted_text = double_permutation_encrypt(text_example, key1, key2)
    print("Encrypted: ", encrypted_text)
    decrypted_text = double_permutation_decrypt(encrypted_text, key1, key2)
    print("Decrypted: ", decrypted_text)


def task3():
    print("--- Table")
    key = "MATRIX"

    encrypted_text = encrypt_columnar(text_example, key)
    print("Encrypted: ", encrypted_text)
    decrypted_text = decrypt_columnar(encrypted_text, key)
    print("Decrypted: ", decrypted_text)
    
    print("--- Vigenere + Table")
    vigenere_key = "CRYPTOGRAPHY"
    encrypted_text = encrypt_vigenere(text_example, vigenere_key)
    table_key = "CRYPTO"
    encrypted_text = encrypt_columnar(encrypted_text, table_key)
    print("Encrypted: ", encrypted_text)
    decrypted_table = decrypt_columnar(encrypted_text, table_key)
    decrypted_text = decrypt_vigenere(decrypted_table, vigenere_key)
    print("Decrypted: ", decrypted_text)
    
    
task1()
task2()
task3()