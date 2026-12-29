print("ELECTRICITY BILL ANALYZER")

previous = float(input("Enter previous meter reading: "))
present = float(input("Enter present meter reading: "))

if present >= previous:

    units = present - previous

    rate = float(input("Enter rate per unit: "))

    bill = units * rate

    print("\n----- BILL DETAILS -----")
    print("Previous Reading:", previous)
    print("Present Reading:", present)
    print("Units Consumed:", units)
    print("Estimated Bill: Rs.", bill)

else:
    print("Invalid meter readings!")