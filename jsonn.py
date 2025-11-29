import json

json_str = '{"id": 235, "brand": "Volvo","qty": 25000, "status": {"isForSale":true}}'

car_data = json.loads(json_str)

print(type(car_data))

print(car_data['brand'])
print(car_data['id'])
print(car_data['status']['isForSale'])


json_str = {"id": 235, "brand": "Volvo",
            "qty": 25000, "status": {"isForSale": True}}

car_data = json.dumps(json_str, indent=1)

print(type(car_data))

print(car_data)


json_str = '{"id": 235, "brand": "Volvo","qty": 25000, "status": {"isForSale":true}}'
json_arr = '[1,2,3]'

car_data = json.loads(json_str)

print(type(car_data))
print(car_data)

my_list = json.loads(json_arr)
print(my_list)
