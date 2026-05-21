# This program allows the user to add, view, and delete notes.  
#The notes are saved in a text file called "MYNOTES.txt" with a timestamp for each note. The user can choose to exit the program when they are done.
# importing the time module to get the current timestamp
import time
print("1.Add notes")
print("2.View notes")
print("3.Delete notes")
print("4.Exit")
# using a while loop to allow the user to perform multiple actions until they choose to exit
while True:
   
   choice=input("Enter your choice: ")
   # Adding a note with a timestamp to the "MYNOTES.txt" file
   if choice=="1":
        Timestamp=time.strftime("%Y-%m-%d %H:%M:%S")
        note=input("Enter your note: ")
        with open("MYNOTES.txt","a") as n:
            n.write(f"{Timestamp}: {note}\n")
     # Viewing the saved notes from the "MYNOTES.txt" file
   elif choice=="2":
        with open("MYNOTES.txt","r") as n:
            print("\nSaved Notes:\n")
            print(n.read())
     # Deleting all notes from the "MYNOTES.txt" file
   elif choice=="3":
        with open("MYNOTES.txt","w") as n:
             print("All notes have been deleted.")
     # Exiting the program
   elif choice=="4":
        print("Exiting...")
        break
   else :
        print("Invalid choice. Please try again.")      