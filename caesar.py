def decryption(ciphertext, key):
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            base = ord('a')
            plaintext += chr((ord(char.lower()) - base - key) % 26 + base)
        else:
            plaintext += char
    return plaintext


def brute_force_attack(ciphertext, dictionary_path):
    with open(dictionary_path, 'r') as file:
        dictionary = set(word.strip().lower() for word in file)

    best_plaintext = ""
    max_real_words = 0

    for key in range(26):
        plaintext = decryption(ciphertext, key)
        real_words_counter = 0

        for word in plaintext.split():
            if word.lower() in dictionary:
                real_words_counter += 1

        if real_words_counter > max_real_words:
            max_real_words = real_words_counter
            best_plaintext = plaintext

    return best_plaintext