print("""
               ==================================================================================
               |                                                                                |
               |                            TIPS FOR STRONG PASSWORD                            |
               |                                                                                |
               ==================================================================================
               |                                                                                |
               |               • Length             :  At least 12 characters                   |
               |               • Uppercase          :  Include A to Z                           |
               |               • Lowercase          :  Include a to z                           |
               |               • Numbers            :  Include 0 to 9                           |
               |               • Symbols            :  Include !, @, #, $, %, &, *              |
               |               • Avoid Reuse        :  Use a unique one per account             |
               |               • Skip Personal Info :  No names, birthdays, or 123456           |
               |               • Use Passphrases    :  e.g., "Coffee-Orbit-94!"                 |
               |                                                                                |
               ==================================================================================
""")

special_character = ["!", "@", "#", "$", "%", "&", "*"]

password = list(input("Enter The Password To Check If Its Strong Or Not: "))
x = []

if len(password) < 12:
    x.append("Password Length Should Be More")
if not any(ch in special_character for ch in password):
    x.append("Use Special Characters To Make A Strong Password!")
if not any(ch.isupper() for ch in password):
    x.append("Use UpperCase Alphabets Too")
if not any(ch.islower() for ch in password):
    x.append("Use LowerCase Alphabets Too")
if not any(ch.isdigit() for ch in password):
    x.append("Use Digits Too")

if x:
    print("\nPassword is NOT strong. Fix these:")
    for item in x:
        print(f"  - {item}")
else:
    print("\nThis Password Is A Strong Password!")