blood_bank = [

    {"B-Bank": "Aster", "location": "kodugallur", "blood_type": "A-", "units": 10},

    {"B-Bank": "MI", "location": "perinjanam", "blood_type": "A+", "units": 15},

    {"B-Bank": "Gurdian", "location": "moonupeedika", "blood_type": "AB-", "units": 11},

    {"B-Bank": "Cooperative", "location": "irinjalakuda", "blood_type": "O+", "units": 20},

    {"B-Bank": "Daya", "location": "thripayyar", "blood_type": "O-", "units": 7}

]

def search_blood(location, blood_type):

    for e in blood_bank:

        if e["location"].lower() == location.lower() and e["blood_type"].upper() == blood_type.upper():

            return e
        
    return None

loca = input("enter ur location: " )

bt = input("enter required blood type: ")

e = search_blood(loca,bt)

if e :

    print(f"\n {e["units"]} units of {bt} blood available at {e["B-Bank"]} ({e["location"]})")
    
    buy = input("Do you want to purchase (yes/no): ").lower()

    if buy == "yes":

        qt = int(input("enter number of units to purchase: "))

        if qt <= e["units"]:

            e["units"] -= qt

            print(f"\n Purchase succesful you bought {qt} units. Remaining stock: {e["units"]}")
        
        else:

            print(f"Units not available")

else:

    print(f"\n no {bt} available in {loca}")

            