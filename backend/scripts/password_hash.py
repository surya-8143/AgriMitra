from getpass import getpass

import bcrypt

password = getpass("Password to hash: ").encode()
hashed = bcrypt.hashpw(password, bcrypt.gensalt()).decode()
print(hashed)
