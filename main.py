import scanner
import decoder
import hash_checker
import bruteforce

while True:

    print("\nCTF TOOLS")
    print("1. Port scan")
    print("2. Base64 decode")
    print("3. Hash check")
    print("4. Bruteforce")
    print("5. Exit")

    choice = input("> ")

    if choice == "1":
        host = input("Host: ")
        scanner.scan_host(host)

    elif choice == "2":
        data = input("Base64: ")
        decoder.base64_decode(data)

    elif choice == "3":
        text = input("Text: ")
        hash_checker.check_hash(text)

    elif choice == "4":
        password = input("Password to find: ")
        wordlist = input("Wordlist file: ")
        bruteforce.bruteforce_login(password, wordlist)

    elif choice == "5":
        break
