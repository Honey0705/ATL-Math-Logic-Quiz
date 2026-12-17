print("=== ATL Math & Logic Tool (Class 6-10) ===")
print("1. Start 5-Question Math Quiz")
print("2. Basic Math Calculator")

choice = input("Apna option chunein (1 ya 2): ")

if choice == "1":
    score = 0
    print("\n--- Quiz Shuru ---")
    
    ans1 = input("Q1. 15 x 4 + 10 kitna hota hai? ")
    if ans1 == "70":
        print("Sahi jawab!")
        score = score + 1
    else:
        print("Galat! Sahi jawab 70 hai.")

    ans2 = input("Q2. Ek triangle ke teeno angles ka sum kitna hota hai? ")
    if ans2 == "180":
        print("Sahi jawab!")
        score = score + 1
    else:
        print("Galat! Sahi jawab 180 hai.")

    ans3 = input("Q3. Series poori karein: 2, 4, 8, 16, ? : ")
    if ans3 == "32":
        print("Sahi jawab!")
        score = score + 1
    else:
        print("Galat! Sahi jawab 32 hai.")

    ans4 = input("Q4. Sabse chhota prime number kaunsa hai? ")
    if ans4 == "2":
        print("Sahi jawab!")
        score = score + 1
    else:
        print("Galat! Sahi jawab 2 hai.")

    ans5 = input("Q5. 200 ka 25% kitna hota hai? ")
    if ans5 == "50":
        print("Sahi jawab!")
        score = score + 1
    else:
        print("Galat! Sahi jawab 50 hai.")

    print("\nAapka Final Score:", score, "/ 5")

elif choice == "2":
    print("\n--- Percentage Calculator ---")
    marks = float(input("Obtained marks dalein: "))
    total = float(input("Total marks dalein: "))
    percent = (marks / total) * 100
    print("Percentage =", round(percent, 2), "%")

else:
    print("Invalid option! Dobara run karein.")
