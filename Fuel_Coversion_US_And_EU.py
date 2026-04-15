def liters_100km_to_miles_gallon(litres):
    #Getting my code ready
    # Defining a constant for km to miles
    constant_for_km_to_miles = 1 / 1609.344
    
    # changing 100km to miles
    changing_100km_to_miles = 100000 * constant_for_km_to_miles
    
    # Defining a constant for litres to gallons
    constant_for_litres_to_gallons = 1 / 3.785411784
    
    # Changing litres to gallons
    changing_litres_to_gallons = litres * constant_for_litres_to_gallons
    
    # Finding miles per gallons
    miles_per_gallons = changing_100km_to_miles / changing_litres_to_gallons
    return miles_per_gallons

def miles_gallon_to_liters_100km(miles):
    #Getting my code ready
    # Defining a constant for miles to km
    constant_for_miles_to_km = 1609.344 
    
    # changing miles to km
    changing_miles_to_km = miles * constant_for_miles_to_km
    
    # Defining a constant for litres to gallons
    constant_for_gallons_to_litres = 3.785411784 * 1
    
    # Changing litres to gallons
    changing_gallons_to_litres = 1 * constant_for_gallons_to_litres
    
    
    # Finding gallons per miles
    gallons_per_miles = (changing_gallons_to_litres / changing_miles_to_km) * 100
    return gallons_per_miles
    
print(liters_100km_to_miles_gallon(3.9))
print(liters_100km_to_miles_gallon(7.5))
print(liters_100km_to_miles_gallon(10.))
print(miles_gallon_to_liters_100km(60.3))
print(miles_gallon_to_liters_100km(31.4))
print(miles_gallon_to_liters_100km(23.5))

