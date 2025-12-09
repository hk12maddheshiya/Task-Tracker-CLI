from storage import read_data
from storage import write_data


## define ID of the task as MAX_ID + 1 for consistency
def findMaxId(data):
    maxId = 0
    for task in data:
        maxId = max(maxId, task["id"])
    
    return maxId
    
## function to add task to list of json files 
## get data from user input and append to json file
## sorting function after adding new task based on due date
def add_task( tittle, description, due_date):
    data= read_data()
    id= findMaxId(data)+1
    data.append({"id":id,"tittle": tittle, "description": description, "due_date": due_date, "completed": False})
    data = sorted(data, key=lambda x: x["due_date"])
    write_data(data)

## listing new tasks
def List_task():
    data=read_data()
    return data

## deleting task but taking Task_id as input
## filtering out task such that task id != input task id and update that to orignal data     
def delete_task(task_id):
    data=read_data()
    filtered_data =[x for x in data if x["id"] != task_id]
    write_data(filtered_data)


## looping over data to find task with given id and marking it as completed
def mark_complete( task_id):
    data=read_data()
    for task in data:
        if task["id"] == task_id:
            task["completed"] = True
    write_data(data)


