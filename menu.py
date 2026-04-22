class Menu:


    def menu_main():
        print("\nWelcome to Redbox!");
        print("1.. Manager Menu") # are you a manager if yes manager menu if no customer menu
        print("2. Customer Menu")
        print("3. Exit")
        return input("Enter choice: 1-3")
    
    








    def manager_menu():
        print("\nMenu for Managers")
        print("1. Add Movie Title")
        print("2. Remove Movie Title")
        print("3. Edit Movie(title, genre, availibility,rental,price...)")
        print("4. Mark as (Return/Complete)")
        print("5. Manage Kiosk Store Information(location,availibility,machine status)")
        print("6. Access reports")
        print("7. Customer Records")
        print("8 Exit")
        return input ("Enter choice: 1-8")

    def report_menu():
        print("\nReport")
        print("Daily Rentals")
        print("Overdue Rentals")
        print("3. Revenue Report")
        print("4. Exit")
        return input("Enter choice: 1-4 ")

    def customer_menu():
        print("\nCustormer Menu")
        print("1. Browse Movie")
        print("2. Search Movies")
        print("3. Rent Movie")
        print("4. Return Movie")
        print("5. View Rental History")
        print("6. Exit")
        return input("Enter choice:1-6 ")




