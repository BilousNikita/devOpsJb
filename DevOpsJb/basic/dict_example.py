# start and stop by {}
# , must be between each key -value pair   
# : must be between key to value
person_1 = {

    "first_name":"Leo",
    "last_name":"Messi",
    "is_artist":False,
    "age":34 

}
person_2 = {

    "first_name":"John",
    "last_name":"Due",
    "is_artist":True,
    "age":44

}

person_1_name = person_1["first_name"]
person_1_updated = person_1.get("first_name","Leonid")
person_1["first_name"] = "Leonal"
person_1["counry"] = "Spain"

if person_1.get("age",0) <  person_2.get("age",0):

    print("person 1 is older")

("code end")