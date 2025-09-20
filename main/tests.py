from cryptography.fernet import Fernet, InvalidToken

# This must be the SAME key that was used to encrypt the token
key = Fernet.generate_key()  # Replace this with the real encryption key
cipher = Fernet(key)

token = 'gAAAAABoyUBXWZfq1JDdloBh54W5uZX7opTq5X6qwilp3ozRIfabKzq5iTrygzHz8XpLdbHGC3NJeWnPSdsnbqRnVLP3AXg5sUF3kYb0Paes2woVuv2Fw38='

def decrypt_customer_name(token: str) -> str:
    try:
        if isinstance(token, bytes):  # Ensure it's a string
            token = token.decode()
        return cipher.decrypt(token.encode()).decode()
    except InvalidToken:
        return "❌ Invalid or corrupted token"
    except Exception as e:
        return f"❌ Unexpected error: {str(e)}"

if __name__ == "__main__":
    print("================================================")
    result = decrypt_customer_name(token)
    print(result)
    print("================================================")
