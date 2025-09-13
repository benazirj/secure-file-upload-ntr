
from defaults import ntru
from ntru import Encrypt
import polynomials

def main():
    

    # Specify the file paths using raw strings
    pub_key_file = r"C:\Users\jbena\Desktop\vaishu\NTRU-main (1) (1)\NTRU-main\src\public_key.txt"
    message_file = r"C:\Users\jbena\Desktop\vaishu\NTRU-main (1) (1)\NTRU-main\src\vaishu.txt"
    output_file = r"C:\Users\jbena\Desktop\vaishu\NTRU-main (1) (1)\NTRU-main\src\encrypt.txt"

    h = None
    message = []
    cipher = None

    # Read message from file
    with open(message_file, "rb") as f:
        i = 0
        N = ntru.N
        currbyte = [0 for _ in range(N)]
        data = True
        while data:
            data = f.read(1)
            j = int.from_bytes(data, "little")
            currbyte[i] = j
            if i == N - 1:
                currbyte = polynomials.reduce_mod(currbyte, ntru.p)
                message.append(currbyte)
                i = 0
                currbyte = [0 for _ in range(N)]
                continue
            i += 1
        if any([i != 0 for i in currbyte]):
            message.append(currbyte)

    # Read public key from file
    with open(pub_key_file, "r") as f:
        h = [int(x) for x in f.readline().split()]
        enc = Encrypt(h, ntru)
        cipher = [enc.encrypt(i) for i in message]

    # Write cipher to file
    with open(output_file, "w") as ou:
        s = "\n".join([" ".join([str(v) for v in row]) for row in cipher])
        ou.write(s)

if __name__ == "__main__":
    main()
