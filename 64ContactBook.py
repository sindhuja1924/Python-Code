import pandas as pd
import os



def addContact():
    name = input("Enter name:")
    phone = int(input("Enter phone no:"))
    data = [[name, phone]]
    # opens list in append mode
    df = pd.DataFrame(data, columns=['name', 'phone'])
    
    # Use 'a' for append mode and header=False to avoid writing the header multiple times
    # If the file doesn't exist, it will be created.
    df.to_csv("contacts.csv", mode='a', header=not os.path.exists("contacts.csv"), index=False) 
    
    print("Added Successfully.")
    print(df)
    print("Saved to contacts.csv")    

def display():
    # Check if the file exists before attempting to open it
    if not os.path.exists("contacts.csv"):
        print("No contacts found. Please add a contact first.")
        return
    
    # Open the file in read mode ('r') instead of read binary ('rb') 
    # as it is a CSV file
    with open("contacts.csv", "r") as f: 
        print("-"*30)
        print("Name\t|\tPhone No.")
        print("-"*30)
        
        # Read the CSV data into a pandas DataFrame
        df = pd.read_csv(f) 
        
        # Iterate through the DataFrame rows and print the data
        for index, row in df.iterrows():
            print(f"{row['name']}\t|\t{row['phone']}")  
def search():
    # Check if the file exists before attempting to open it
    if not os.path.exists("contacts.csv"):
        print("No contacts found. Please add a contact first.")
        return
    
    # Open the file in read mode ('r') instead of read binary ('rb') 
    # as it is a CSV file
    with open("contacts.csv", "r") as f: 
        
        
        # Read the CSV data into a pandas DataFrame
        df = pd.read_csv(f) 
        name=input("Enter name to search:")
        # Iterate through the DataFrame rows and print the data
        for index, row in df.iterrows():
            if row['name']==name:
              print("-"*30)
              print("Name\t|\tPhone No.")
              print("-"*30)
              print(f"{row['name']}\t|\t{row['phone']}")  

def update():
  # Check if the file exists before attempting to open it
    if not os.path.exists("contacts.csv"):
        print("No contacts found. Please add a contact first.")
        return
    
    # Open the file in read mode ('r') instead of read binary ('rb') 
    # as it is a CSV file
    with open("contacts.csv", "r") as f: 
        
        
        # Read the CSV data into a pandas DataFrame

        name=input("Enter name to updated:")
        # Iterate through the DataFrame rows and print the data
        for index, row in df.iterrows():
            if row['name']==name:
              print("-"*30)
              print("Name\t|\tPhone No.")
              print("-"*30)
              print(f"{row['name']}\t|\t{row['phone']}") 
              phone=int(input("Enter updated number:"))
              df.at[index, 'phone'] = phone
              df.to_csv("contacts.csv", index=False)
              print("Updated Successfully.")
def delete():
    # Check if the file exists before attempting to open it
    if not os.path.exists("contacts.csv"):
        print("No contacts found. Please add a contact first.")
        return

    # Read the CSV data into a pandas DataFrame
    df = pd.read_csv("contacts.csv")
    name = input("Enter name to delete:")

    # Find the index of the row to delete
    index_to_delete = df[df['name'] == name].index #indexofthevaluethatmatchestheinput

    # Delete the row if found
    if not index_to_delete.empty:
        df = df.drop(index_to_delete)
        df.to_csv("contacts.csv", index=False)
        print("Deleted Successfully.")
    else:
        print("Contact not found.")
    


while True:
    print("-"*30)
    print("Press 1-Add a new contact.")
    print("Press 2-Display all contacts.")
    print("Press 3-Search a contact.")
    print("Press 4-Update a contact.")
    print("Press 5-Delete a contact.")
    print("Press any other number to EXIT.")
    print("-"*30)

    choice= int(input("Enter a choice:"))

    if choice == 1:
        addContact()
    elif choice == 2:
        display()
    elif choice == 3:
        search()
    elif choice == 4:
        update()
    elif choice == 5:
        delete()
    else:
         break
