"""
8. Store a correct OTP 5678.
Ask user to enter OTP.
Display "Verified" or "Invalid OTP".

"""
db_otp = 5678

otp = int(input("Enter the otp...:"))

if db_otp == otp:
    print("Verified")

else:
    print("Invalid OTP")
