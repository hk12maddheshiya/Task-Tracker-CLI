import os, json


## reading data from json file
def read_data():
    if(os.path.exists("tasks.json")):
        with open("tasks.json") as json_file:
            data = json.load(json_file)
    return data

## writing data to json file
def write_data(data):
    if(os.path.exists("tasks.json")):
        with open("tasks.json", "w") as json_file:
            json.dump(data, json_file)    
        
