my_task =[]
import json
try:
     with open  ("todo.json","r") as f:
        my_task = json.load(f)
except FileNotFoundError:
    my_task = []
def add_task():
    while True:
        a= input("Enter the task:")
        my_task.append(a)
        print('Add Sucessfully')
        b =input("Do you want to add more task")
        b= b.lower()
        if b == 'no':
            break
def veiw_task():
    for index,task in enumerate(my_task,start=1):
        print(f"{index}.{task}")
def main():
    my_task =[]    
while True:
    print("""Menu
          1. Add Task
          2.Veiw Task
          3.Exist""")
    choise= input('Select one Option:')
    if choise == '1':
        add_task()
    if choise == '2':
        veiw_task()
    if choise == '3':
     with open  ("todo.json","w") as f:
        json.dump(my_task,f,indent =4) 
        print('Exist Sucessfully ')       
        break     
if __name__ == "__main__":
    main()
        