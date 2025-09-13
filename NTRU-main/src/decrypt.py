
from defaults import ntru
from ntru import Keys
import polynomials

def main():
    """
    Driver Code
    """

    # Specify the file paths
    private_key_file = r"C:\Users\jbena\Desktop\vaishu\NTRU-main (1) (1)\NTRU-main\src\private_key.txt"
    encrypted_message_file = r"C:\Users\jbena\Desktop\vaishu\NTRU-main (1) (1)\NTRU-main\src\encrypt.txt"
    output_file = r"C:\Users\jbena\Desktop\vaishu\NTRU-main (1) (1)\NTRU-main\src\decrypted_message.txt"

    key = None
    matrix = None
    plain = None

    # Read private key from file
    with open(private_key_file, "r") as filey:
        f = [int(x) for x in filey.readline().split()]
        g = [int(x) for x in filey.readline().split()]
        key = Keys(ntru, f, g)

    # Read encrypted message from file
    with open(encrypted_message_file, "r") as f:
        matrix = [[int(x) for x in line.split()] for line in f.read().splitlines()]

    # Decrypt the message
    decrypted_message = [key.decrypt(x) for x in matrix]
    while decrypted_message[-1][-1] == 0:
        decrypted_message[-1] = decrypted_message[-1][:-1]

    # Write decrypted message to file
    with open(output_file, "wb") as f:
        plain = [[(int(x)).to_bytes(1, "little") for x in row] for row in decrypted_message]
        flatten = lambda x: [i for sublist in plain for i in sublist]
        plain = flatten(plain)
        for i in plain:
            f.write(i)

if __name__ == "__main__":
    main()
