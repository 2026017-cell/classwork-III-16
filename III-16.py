# application of automation

# residents.txt

# door#
# resident_name
# money

# read the txt
#  for loop the lines
# grab the variables from the txt and insert them into notice
# write the notice om a new file calledd "notice_{apt}.txt"

# The notice

# BZDistrict, 14th khoroo
# Apartment#:
# Resident:
# Your unpaid fee is: ___MNT
# Please pay within 15 days.

with open("residents.txt", "r") as file:
    lines = file.readlines()
    for line in lines:
        Apartment_number, Resident, Amount_owed = line.strip().split(",")
        print(Apartment_number, Resident, Amount_owed)
        notice = (f"This is a notice\n\nBZDistrict, 14th khoroo\nApartment number: {Apartment_number}\nResident Mr/Ms: {Resident}\n\nYour unpaid fee is: {Amount_owed}MNT \n\nPlease pay within 15 days.")
        with open(f"notice_{Apartment_number}txt", "w") as file:
            file.write(notice)
         