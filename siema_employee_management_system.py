FILE_NAME = "employee.txt"

def add(n, eid, s):
    try:
        with open(FILE_NAME,"a") as file:
            file.write(f"{n} | {eid} | {s}\n")
        return True
    except:
        return False

def view():
    try:
        with open(FILE_NAME, "r") as file:
            rec = file.readlines()
            
            if len(rec)==0:
                print("No employee records found.\n")
            else:
                print("\nRecords:\n")
                for i, r in enumerate(rec, start=1):
                    print(f"{i}.{r.strip()}")
                print()
    except FileNotFoundError:
        print("\n!!No records available!!")     
        
def menu():
    while True:
        print("Employee Management System: ")
        print("1. Add Employee")                       
        print("2. View Employee List")                       
        print("3. Exit")
        
        c = input("Choose Option: ")   
        
        if c=="1":
            n= input("Enter Name: ")                    
            eid= input("Enter ID: ")                    
            s= input("Enter Salary: ") 
            
            suc = add(n,eid,s)
            
            if suc:
                print("\nEmployee added successfully!\n")
            else:
                print("\nUnable to add at the moment !!X!!.")
                
        elif c=="2":
            view()
        elif c=="3":
            print("Initiating Exit Sequence.......")
            break
        else:
            print("Invalid Option, Please Try Again.\n") 
            
menu()                  