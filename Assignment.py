#Starting the  project after a thorough read of the Assesment Specification 
import os # to make sure the report is saved in the same folder
from datetime import datetime#for the date and time we need on the report genertaion function 
import time   # for task time simulation 

workers=[{'id':'w1' ,'status':'idle'},
         {'id':'w2','status':'idle'},
         {'id':'w3','status':'idle'},
         {'id':'w4','status':'idle'},
         {'id':'w5','status':'idle'},
         ]
robots=[{'id':'r1','status':"idle"},
        {'id':'r2','status':"idle"},
        {'id':'r3','status':"idle"},
        {'id':'r4','status':"idle"},
        {'id':'r5','status':"idle"},
        ] 
# here i have taken 5 robots and 5 workers for this program . This will be our worforce to which we can later add and remove 

# The add worker function adds new workers and stops users from adding alredy added workers 
def add_worker():
    new_worker=input("enter id ")
    new_worker=new_worker.strip()
    for worker in workers :
        if worker['id']==new_worker :
            print("worker already exixts ")
            return                                      #technically an else condition,we break here in a way 
    workers.append({"id": new_worker ,'status':"idle"})
    print("worker added successfully ") 

#The remove worker function .It removes workers that are idle and stops user from removing workers that are busy 
def remove_worker():
    remove_worker=input("enter worker id to remove ")
    for worker in workers :
        if worker['id']==remove_worker:
            if worker['status']=='idle':
              workers.remove(worker)
              print("Worker removed successfully ")
              return 
            else:
                print("The worker your trying to remove is busy  ")
                return 
    print("worker you are trying to remove does not exist")
#The add robot function . It adds new robots and stops the user from adding previously added robots 
def add_robot():
    new_robot=input("enter id ")
    new_robot=new_robot.strip()
    for robot in robots :
        if robot['id']==new_robot :
            print("robot already exixts ")
            return  
    robots.append({"id": new_robot ,'status':"idle"})
    print("robot added successfully ")
#The remove robot function . It removes idle robots but stops the user from removing busy robots and checks if the robot  being removed exists or not 
def remove_robot():
    remove_robot=input("enter robot id to remove ")
    for robot in robots :
        if robot['id']==remove_robot:
            if robot['status']=='idle':
              robots.remove(robot)
              print("robots removed successfully ")
              return 
            else:
                print("The robots your trying to remove is busy  ")
                return 
    print("robot you are trying to remove does not exist") 

# defining an empty dict before our load inventory function . 
inventory = {}

#the load_inventory function deals with opening a file given  by the user and scaning it to add items from the file to our inventory with their quantities 
def load_inventory(filename):

    try:                                                       #using try catch for error handling 
        with open(filename, "r") as file:                      #r here means read mode as we have to sacn through the file , open is for opening the file 

            for line_number, line in enumerate(file, start=1): #  we use enumerate to get two important values , line number and line it allows
                                                               #us to tell the user exactly where in his file has he used an invalid format
                                                                

                line = line.strip()                            #removing whitespaces 

                                                               
                                                                # Skip empty lines
                if not line:
                    continue

                # Check whether the line contains a comma
                if "," not in line:          
                                            # this line was to  make the program more easy for the user to use 
                                             # we actually use logic and conditionals  enumerate helps us to access at which line we are currently at
                                             #it tells us the line number and the actual line , then we use this if to filter out lines that are in the wrong format
            
                    print(f"Invalid line {line_number}: {line}")   #here we give valuable output to the user , if a line is not in format in the file 
                                                                    #we tell the user the exact line numebr and line 
                    continue            # save the line  thats valid and skip whats invlaid 

                item, quantity = line.split(",", 1)        #the 1 at the end is the max no of times python will split a line . used to sort data properly 
                                                           #forexample if we had laptops gaming 50 , with this 1 our output becomes "laptop","gaming,50"
                                                           #without 1 it just becomes three items

                try:                                       #try catch so the progarm still runs
                    quantity = int(quantity)               # making sure that quantity is identified as an int type

                except ValueError:                         #error handling for wrong quantity format 
                    print(f"Invalid quantity on line {line_number}")
                    continue

                inventory[item.strip()] = quantity         

        print("Inventory loaded successfully")

    except FileNotFoundError:                               #in case the user doesnt actually upload the file 
        print("File not found")

    except FileNotFoundError:                               #user gives us the wrong file path 
        print("File not found. Please check the file path.")

    except UnicodeDecodeError:                              #if the given file is in incorrect format . 
        print("Invalid file format. Please provide a valid inventory text file.") 


# The update stock function allowing to add and update stock.

def update_stock(item_name, quantity_to_add):
    if not isinstance(quantity_to_add, int) or quantity_to_add <= 0: #instinance checks if the value belongs to a particular data type 
                                                                    # the "," after that check if its that data type . here it check if its an integer or not 
        print("Quantity must be a positive whole number.")          # basically if a quantity given by the user is not a integer or is less than 0 we show error
        return                                                      # we in a way use return to break our function and move on . we use or as even if one of these conditions is true we show error 
                                                                    # making sure that  the user enters the right values 

    if item_name in inventory:                                      #checking if the item the user wants to upload already exists in the inventory
                                                                    
        inventory[item_name] += quantity_to_add                     #if it exists already we will just add it more units 
        print(f"Stock updated. {item_name}: {inventory[item_name]} units")

    else:                                                           #if the item is  new we will add the item as well as the quantity
        inventory[item_name] = quantity_to_add
        print(f"New item added. {item_name}: {inventory[item_name]} units") 

#an empty task list before we start our assign task function 
tasks=[] 
# Assign task function . This function is used to assign tasks to robots and workers 

def assign_task(task_type, duration):

    if not isinstance(duration, int) or duration <= 0:                #making sure user enters a valid time
                                                                      #instinance checks if the value entered is an int
        print("Duration must be a positive whole number of seconds.")
        return

    if not task_type.strip():                                     # making sure that an empty string is not stored as a task type 
        print("Task type cannot be empty.")       
        return

    available_worker = None                                   #declaring two variables we will use below and assigning them none as a placeholder
                                                               # unless we find a available worker or robot this value will always be none 
    available_robot = None

    for worker in workers:
        if worker['status'] == "idle":
            available_worker = worker
            break

    for robot in robots:
        if robot['status'] == "idle":
            available_robot = robot
            break

    if available_worker is None or available_robot is None:
        print("Cannot assign task: no available worker or robot.") # if everyone is busy cant assign task 
        return

    available_worker['status'] = "busy"                            # if the workers and robots are free we assign the task and change their status to busy 
    available_robot['status'] = "busy"

#defining a task dict with key and values we will use ahead as variables to trak tasks and to display them 
    task = {
        'type': task_type,                                         
        'robot_id': available_robot['id'],
        'worker_id': available_worker['id'],
        'duration': duration,
        'remaining_time': duration,
        'start_time': time.time(),
        'status': "in progress"
    }

    tasks.append(task)                     # adding the task entered by the suer to the universal task dict 

    available_worker['task'] = task_type   # staoring the task
    available_robot['task'] = task_type

    print(
        f"Task '{task_type}' assigned successfully to "   
        f"worker {available_worker['id']} "
        f"and robot {available_robot['id']}."
    )


    #here is the part where the user can check up  on  assigned tasks and also update any compeleted tasks 

# The check status function . We use this to track tasks and see whats up and how much time remains for each task . 
def check_status():

    current_time = time.time()                #stores the current time in seconds using time.time()which gives us current time in seconds then we store it in anotehr varaibles 


    for task in tasks:

        if task['status'] == "in progress":                     

            elapsed_time = current_time - task['start_time']       # simulating how muhc time has it been since the task started 

            task['remaining_time'] = max(                          #max ensures always that we have a positive time
                0,                                                 #we find the remaining time for the task
                task['duration'] - int(elapsed_time)               #the 0 in the max function gives us the smallest value of remaining time thats 0
            )                                                      #therefore protecting it from becoming negative 

            if task['remaining_time'] == 0:

                task['status'] = "completed"

                for worker in workers:
                    if worker['id'] == task['worker_id']:          
                        worker['status'] = "idle"                  #if a task is completed we remove the worker 
                        worker.pop('task', None)                   #we use pop and none to remove rather than the remove function itslef-
                        break                                      #-as it does not show an error if the key we try to remove does not exist

                for robot in robots:
                    if robot['id'] == task['robot_id']:
                        robot['status'] = "idle"
                        robot.pop('task', None)
                        break

                print(f"\nTask '{task['type']}' has been completed.")

# The display status function . This function displays the status of the entire wharehouse at any given point 
def display_status():

    # Update task timers before displaying anything. we make sure that every task has been made up to date by calling the check status first
    check_status()

    print("\n---------- CURRENT WAREHOUSE STATUS ----------")

    # Display robots
    print("\nROBOTS:")

    for robot in robots:
        print(f"ID: {robot['id']}, Status: {robot['status']}")

        if robot['status'] == "busy":
            print(f"    Current task: {robot['task']}")               #if a robot is busy then only print their task

    # Display workers
    print("\nWORKERS:")

    for worker in workers:
        print(f"ID: {worker['id']}, Status: {worker['status']}")

        if worker['status'] == "busy":
            print(f"    Current task: {worker['task']}")

    # Display inventory
    print("\nINVENTORY:")

    if not inventory:                                            # just in case the user does not upload the file 
        print("No inventory items available.")
    else:
        for item, quantity in inventory.items():                 #.items()returns the key and value . we use it to get the key and value and 
                                                                #assign that value to ietm and quantity respectively
            print(f"Item: {item}, Stock: {quantity}")

    # Display active tasks
    print("\nACTIVE TASKS:")

    active_tasks_found = False                                 #using the same logic as in assign_task function we keep active tasks as a bool and 
                                                               #equal to flase

    for task in tasks:
        if task['status'] == "in progress":

            active_tasks_found = True                          #if we find a active task then it becomes true 

            print(
                f"Task: {task['type']} | "
                f"Robot: {task['robot_id']} | "
                f"Worker: {task['worker_id']} | "
                f"Remaining time: {task['remaining_time']} seconds | "
                f"Status: {task['status']}"
            )

    if not active_tasks_found:
        print("No active tasks.")

    # Display completed tasks
    print("\nCOMPLETED TASKS:")

    completed_tasks_found = False

    for task in tasks:
        if task['status'] == "completed":

            completed_tasks_found = True

            print(
                f"Task: {task['type']} | "
                f"Robot: {task['robot_id']} | "
                f"Worker: {task['worker_id']} | "
                f"Status: {task['status']}"
            )

    if not completed_tasks_found:
        print("No completed tasks.")

    print("\n==============================================")

# The report function .This function gives the user a report of everything that happened in the wharehouse that day . 

def generate_report():

    check_status()                                 #This function updates the time of all of our tasks.we call it to make sure that we dont add completed tasks to the report 
                           
    report_time = datetime.now()                   #this stores the current time in a variable sing dateime and .now()function 

    report_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "daily_report.txt")  #making sure that the report file is saved to the same folder as the python file so the user can find it easily

    with open(report_path, "w") as file:  #here we open the file in write mode 'w' and use with so that it closes it self     

        file.write("--- Warehouse Daily Report ---\n")             #we use file.write to make the actual report 
        file.write(f"Date: {report_time.strftime('%Y-%m-%d')}\n")  #report time is the current time and strftime is used to seperate date and time
        file.write(f"Time: {report_time.strftime('%H:%M:%S')}\n")  #%y means 4 digit year , %m is month,%d is day ,%h is the hour ,%m is the minute and %s is the seconds 

        file.write("\nCompleted Tasks:\n")

        completed_tasks_found = False

        for task in tasks:
            if task['status'] == "completed":

                completed_tasks_found = True                       #if a completed task is formed write it in a report 
                                                                      
                file.write(
                    f"- Task: {task['type']} | "
                    f"Robot: {task['robot_id']} | "
                    f"Worker: {task['worker_id']} | "
                    f"Status: {task['status']}\n"
                )

        if not completed_tasks_found:                              #if no tasks were completed 
            file.write("No completed tasks during this simulation.\n")

        file.write("\nFinal Inventory Levels:\n")

        if not inventory:
            file.write("No inventory items available.\n")           #error message if the user did not upload the inventory file 

        else:
            for item, quantity in inventory.items():                # stating the invnetory file if the user did upload it . 
                file.write(f"- {item}: {quantity}\n")

        print(f"Report generated successfully: {report_path}")        # final message . 

#The menu with which the user intereacts with the program 
def main_menu():  #we keep the while loop inside the function for better organisation 

    while True:    #keeps the loop running 

        print("\n---------- WAREHOUSE MANAGEMENT SYSTEM ----------") 

#The menu gives the entire functionality of the program giving the user everything he can do 
        print("1. Load inventory")
        print("2. Add worker")
        print("3. Remove worker")
        print("4. Add robot")
        print("5. Remove robot")
        print("6. Update stock")
        print("7. Assign task")
        print("8. Display warehouse status")
        print("9. Generate report")
        print("10. Exit")  #The program keeps running until the user decides to exit 

        choice = input("\nEnter your choice (1-10): ").strip()  #asking the suer for an option and uisng .strip() to remove whitespace

        if choice == "1":          #if the user wishes to upload the inventory file 

            filename = input("Paste the full path of your inventory file: ").strip()         # we ask him for the entire path of the file so its easier to locate 
            filename=filename.strip('"').strip("'")  # uses strip to remove any quotation marks single or double used by the user 
            load_inventory(filename)

        elif choice == "2":

            add_worker()

        elif choice == "3":

            remove_worker()

        elif choice == "4":

            add_robot()

        elif choice == "5":

            remove_robot()

        elif choice == "6":                          #if the user wnats to update the stock 

            item_name = input("Enter item name: ").strip()     

            try:                                     #try catch for handling wrong values 
                quantity = int(input("Enter quantity to add: "))
                update_stock(item_name, quantity)

            except ValueError:
                print("Please enter a valid whole number.")

        elif choice == "7":                          #assigning a task 

            task_type = input("Enter task type: ").strip()

            try:                                    #asking user for time it will take to complete a task
                duration = int(input("Enter task duration in seconds: "))
                assign_task(task_type, duration)

            except ValueError:                      #error handling in case the user enters something wrong 
                print("Please enter a valid whole number for duration.")

        elif choice == "8":                         

            display_status()

        elif choice == "9":

            generate_report()

        elif choice == "10":                      #in case the user wants to exit the program 

            print("Exiting Warehouse Management System.")
            break

        else:                                      #in case the user presses the wrong option 

            print("Invalid choice. Please select an option between 1 and 10.")


# Start the warehouse management system
main_menu()

 



    
            


 


     

        
