#rent calculator
print("RENT CALCULATOR")
rent = int(input("enter your hostel's rent = "))
food = int(input("enter the amount of food ordered = "))
el_unit = int(input("enter the total number of used electricity units = "))
unit_value = int(input("enter the cost of one unit = "))
person = int(input("how many person live in hostel = "))
#calculation
total_elcricity_bill = unit_value*el_unit
total_sum = rent+food+total_elcricity_bill
final_sum = total_sum/person
print(f"every person will give the sum of {final_sum} rupees" )
