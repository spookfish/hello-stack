   1 import json
   2 
   3 def greet():
   4     with open("config/greeting.json") as f:
   5         data = json.load(f)
   6     return f'{data["greeting"]}, world!'
