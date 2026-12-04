# import json
# student={
#     "name":"Yogeshwar",
#     "age":20,
#     "Skills":"Python"
# }
# json_data=json.dumps(student)
# print(json_data)

# import json
# json_data='{"name":"Yogeshwar","age":20}'
# student=json.loads(json_data)
# print(student["name"])

#To write or add data to json file.

# import json
# customer={
#     "name":"Yogeshwar",
#     "skills":"Python",
#     "age":20
# }
# with open("customer.json","w") as file:
#     json.dump(customer,file,indent=4)

#To read the data we want to.

# import json
# with open("customer.json","r") as file:
#     data=json.load(file)
# print(data["name"])
# print(data["age"])

# import json
# response='''
# {
#     "status": "success",
#     "customer": {
#         "name": "Yogesh",
#         "email": "yogesh@example.com",
#         "plan": "Premium"
#     }
# }'''
# data=json.loads(response)
# if data["status"]=="success":
#     customer=data["customer"]
#     print("Name:",customer["name"])
#     print("Gmail:",customer["email"])
 

import json

# student={}

# student["name"]=input("Enter your name:")
# student["age"]=input("Enter your age:")
# student["skill"]=input("Enter you skill:")

# with open("customer.json","w") as file:
#     json.dump(student,file,indent=4)
# print("\n Student Information saved")

# with open("customer.json","r")as file:
#     data=json.load(file)
# print("/nStudent Details")
# for key,value in data.items():
#     print(key,":",value)

import json
# student={
#   
#     "customer": {
#         "name": "Yogesh",
#         "email": "yogesh@example.com",
#         "plan": "Premium"
#     }
# }
# with open("customer.json","w") as file:
#     json.dump(student,file,indent=4)
# print("\n Student details added successfully.")
# with open("customer.json","r") as file:
#     data=json.load(file)
# print("\n Student Details")
# for key,value in data.items():
#     print(key,":",value)