# import flask

# # print("Hello World")

# import pyjokes

# """joke = pyjokes.get_joke()
# print(joke)"""


# print('''Tu agar meri, yeh hawayein teri
# Tu agar meri, saari raahein teri
# Tu agar meri, main hoon tera
# Tu agar meri, yeh ujaale tere
# Tu agar meri, dil hawale tere
# Tu agar meri, main hoon tera

# Betaab-sa mohabbat ka tu inqalaab hai
# Mera jahaan teri baahon mein khwaab, khwaab hai

# Gehra hua, gehra hua
# Rang aashiqui gehra hua
# Gehra hua, gehra hua
# Dariya dua gehra hua
# Tera hua

# Tu agar meri, yeh hawayein teri
# Tu agar meri, saari raahein teri
# Tu agar meri, main hoon tera''')
# import pyttsx3
# engine = pyttsx3.init()
# engine.say("you will turn gay soon, hahahaha")
# engine.runAndWait()

import os

# Path to the directory
directory = "."

# Get and print all items in the directory
contents = os.listdir("/")

print("Directory contents:")
for item in contents:
    print(item)