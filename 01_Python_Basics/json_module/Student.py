import json

python_obj = {"name": "Raj", "email": "raj@gmail.com", "message": "Hello World!"}

json_str = '{"name": "Bhupendra Singh", "isTeacher": false}'
print(type(json_str))

py_obj = json.loads(json_str)
print(type(py_obj), py_obj)

json_obj = json.dumps(python_obj)
print(type(json_obj), json_obj)



