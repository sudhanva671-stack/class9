total=100
#country="US"
country="AU" 
if country=='US':
    if total<=50:
        print("Shipping cost is 50$")
    elif total<=100:
        print("Shipping cost is 25$")
    elif total<=150:
        print("Shipping cost is 5$")
    else:
        print("Shipping is free")
    
if country=='AU':
    print("Shipping cost is 100$")
else:
    print("free Shipping")
    