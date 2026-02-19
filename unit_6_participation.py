# Defining the animals as dictionaries and giving them their breed and owner name

animal_1 = {}
animal_1['type']= 'border collie'
animal_1['owner_name']= 'Dave'

animal_2 = {}
animal_2['type']= 'maine coon'
animal_2['owner_name']= 'Sarah'

animal_3 = {}
animal_3['type']= 'persian'
animal_3['owner_name']= 'John'

animal_4 = {}
animal_4['type']= 'german sheperd'
animal_4['owner_name']= 'Mary'
# Creating list of animal dictonary
list_animals = [animal_1, animal_2, animal_3, animal_4]
index = 0


#Creating for loop to read off each owner name and animal type
for index in range(len(list_animals)):
    print(f"Animal {index + 1}: Type = {list_animals[index]['type']}, Owner = {list_animals[index]['owner_name']}")
