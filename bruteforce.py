def bruteforce_login(password, wordlist):

    with open(wordlist) as f:
        for word in f:
            word = word.strip()

            if word == password:
                print("[+] Password found:", word)
                return

    print("Not found")
