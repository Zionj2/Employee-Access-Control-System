import hashlib # Creates digital fingerprints
from pathlib import Path

# Employess authorized to access the company system
authorized_users_employee = [
    "zion johnson",
    "manager",
    "jame pol"
]
#blocked restricted from Zion's personal files
blocked_users_from_zion_johnson = [
    "manager",
    "jame pol"
]

# Set stores unique IP addresses
blocked_manager_ips = {"192.0.2.10"}

# Dictionary stores security permissions
permissions = {
    "zion johnson": "Full access",
    "james pol": "Read-only access",
    "manager": "Read-only access"
}

# Ask the employee for their username
username = input("Enter employee username").strip().lower()

# Verify what the user entered
print(f"DEBUG: Username enterd = {username!r}")

# Check company system authorization
if username in authorized_users_employee:

    print("Compony access granted")
    print(permissions.get(username))

    #Check personl file restrictions
    if username in blocked_users_from_zion_johnson:
        print("Personal file access denied")

    else: 
        print("Zion Johnson Personal file access granted")

else:
    print("Unauthorized user. Access denied.")


from pathlib import Path

# Create a confidential file
file = Path("zion_johnson.txt")

# Create the file without overwriting an existing file 
if not file.exists():
    file.write_text("CONFIDENTIAL: Zion Johnson security records")

# Restrict operations sysytem permissions to the file owner
file.chmod(0o600)