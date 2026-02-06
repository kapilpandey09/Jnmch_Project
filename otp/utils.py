import hashlib

def hash_otp(otp):
    return hashlib.sha256(otp.encode()).hexdigest()

def verify_otp(otp, hashed):
    return hash_otp(otp) == hashed
