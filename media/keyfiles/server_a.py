from itsdangerous import URLSafeSerializer

# Assuming 'customer' is a dictionary or object with the correct attributes
customer = {
    "name": "John Doe",
    "start_date": "2023-01-01",
    "end_date": "2023-12-31"
}



# # Serialize the dictionary into a string token
# token = s.dumps({
#     "username": customer["name"],
#     "start_date": customer["start_date"],
#     "end_date": customer["end_date"]
# })

# Deserialize the token back into a dictionary
SECRET = 'pbkdf2_sha256$1000000$ze80sg6KQSJlZaYQxwSFog$Un19zGwWaBA/sei9b0uAtNKA++D0+lpx3MxTl9sKi5g='
s = URLSafeSerializer(SECRET)
decoded_data = s.loads('.eJyrViotTi3KS8xNVbJSSlTSUSouSSwqiU9JLAEJGBkYmeoaWOoaWgBlUvNSMMQtlWoBpFsSog.-ya0QtoYPiNTxl8YzrxM8kqv5kE')

# print(f"Token: {token}")
print(f"Decoded data: {decoded_data}")