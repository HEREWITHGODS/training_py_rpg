language_level, work_experience = int(input("What is your English language level? (0-10) ")), int(input("What is your work experience? (years)"))
employer_offer = input("Do you have an offer of employer? (Y/N) ")
if employer_offer == "Y":
    employer_offer = True
else:
    employer_offer = False

if language_level > 7 and work_experience > 2:
    print("Congratulations, visa has been approved.")
elif language_level >=7 and work_experience >=1 and employer_offer == True:
    print("Visa was approved as High-Skilled.")
elif language_level < 5:
    print("Go learn English, Bro")
else:
    print("Gain work experience or find an offer.")