medical_cause=input("Did u have any medical cause (Y/N)").strip().upper()

if medical_cause=='Y':
    print("Allowed for exam")
else:
    attend=int(input("enter the attendance reqd:"))
    if attend>=75:
        print("Allowed")
    else:
        print("Not allowed")