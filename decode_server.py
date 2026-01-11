import socket
from caesar import brute_force_attack

MORSE_TO_CHAR = {
    ".-": "A", "-...": "B", "-.-.": "C", "-..": "D", ".": "E",
    "..-.": "F", "--.": "G", "....": "H", "..": "I", ".---": "J",
    "-.-": "K", ".-..": "L", "--": "M", "-.": "N", "---": "O",
    ".--.": "P", "--.-": "Q", ".-.": "R", "...": "S", "-": "T",
    "..-": "U", "...-": "V", ".--": "W", "-..-": "X", "-.--": "Y",
    "--..": "Z",
    "-----": "0", ".----": "1", "..---": "2", "...--": "3", "....-": "4",
    ".....": "5", "-....": "6", "--...": "7", "---..": "8", "----.": "9"
}

def decode_morse(morse_text):
    morse_text += ' '
    message = ''
    morse_char = ''

    for letter in morse_text:
        if letter in '.-':
            morse_char += letter

        elif letter == ' ':
            if morse_char:
                try:
                    message += MORSE_TO_CHAR[morse_char]
                except KeyError:
                    return "Error in Morse Code"
                morse_char = ''

        elif letter == '/':
            if morse_char:
                try:
                    message += MORSE_TO_CHAR[morse_char]
                except KeyError:
                    return "Error in Morse Code"
                morse_char = ''
            message += ' '

    return message

dictionary_path = "words.txt"
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(("localhost", 5001))
server_socket.listen()
print( "Server is up and running" )
(client_socket, client_address) = server_socket.accept()
print( "Client connected" )
data =  client_socket.recv(1024).decode()
client_socket.send("Chose decoding: Morse = 1, Caesar = 2".encode())
choice =  client_socket.recv(1024).decode()
msg = ""
if choice == "1":
    msg = decode_morse(data)
elif choice == "2":
    msg = brute_force_attack(data, dictionary_path)
    print(msg)
client_socket.send(msg.encode())

client_socket.close()
server_socket.close()
print("Server closed.")