from itsdangerous import URLSafeSerializer

SECRET = 'pbkdf2_sha256$1000000$ky64usEohLKxfGE5vkc2bN$QddqXy+shbU0mGo0ONsyqIKYTqXxJbWvJceif8YBDu8'
s = URLSafeSerializer(SECRET)

data = s.loads('.eJyrViotTi3KS8xNVbJSSkzJzcxT0lEqLkksKolPSSwBCRoZGJnqGljqGloAZVLzUjDELZVqARIVFEo.OiEMdJ6ZTd3Y2Y2f55Clin15yQM')
print(data)
