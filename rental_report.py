class RentalReport: #turn into object based class

    def daily_report(rentals):
        if len(rentals) == 0:
            print("No Rentals")
            return
    
        rentals.sort(key=lambda r: r.rdate)

        current_date = rentals[0].rdate
        count = 0

        print("\nDaily Rental")


        for r in rentals:
            if r.rdate == current_date:
                count += 1
            else:
                print(current_date, "Total Rentals", count)

                current_date = r.rdate
                count = 1

        print(current_date,"Total Rentals", count)

    def overdue(rentals):

        print("\nOverdue Rentals:")

        for r in rentals:
            if r.status == "Rented":
                print(r)