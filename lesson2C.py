# python dictionary
person={
    "firstname"  : "John",
    "lastname"   :  "Doe",
    "age"        : 22    ,
    "Salary"     : 44000  ,
    "favourite_colors"  : ["blue","green"]
}
print(person)

# accessing key value
print(person["firstname"])
print(person["lastname"])

# update key value pairs
person["age"]=34
print(person)
person["firstname"]="Myles"
print(person)
person["lastname"]="ras"
print(person)
person["Salary"]=5500000
print(person)
person["favourite_colors"]="yellow","green"
# adding a new key value pair
person["passport"]="4200w"
print(person)

# delete the salary
del person["Salary"]
print(person)
# delete the first name
del person["firstname"]
print(person)
