import base64

def base64_decode(data):
    try:
        decoded = base64.b64decode(data).decode()
        print("Decoded:", decoded)
    except:
        print("Error decoding")
