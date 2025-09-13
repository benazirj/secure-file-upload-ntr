"""
Justin Baum and Jadon Schuler
2 December 2020
gen_key.py
Driver code for NTRU Key Generation
"""
from ntru import NTRU, Keys
from defaults import *

def main():
    """
    Driver Code
    """

    key = Keys(ntru)

    # Write private key to file
    with open("private_key.txt", "w") as f:
        f.write(" ".join([str(i) for i in key.f]))
        f.write("\n")
        f.write(" ".join([str(i) for i in key.g]))
        f.write("\n")

    # Write public key to file
    with open("public_key.txt", "w") as f:
        f.write(" ".join([str(i) for i in key.h]))
        f.write("\n")

    # Print private key
    print("Private Key:")
    print(" ".join([str(i) for i in key.f]))
    print(" ".join([str(i) for i in key.g]))

    # Print public key
    print("\nPublic Key:")
    print(" ".join([str(i) for i in key.h]))

if __name__ == "_main_":
    main()