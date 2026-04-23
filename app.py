from menu import Menu

from movie_file_handler import MovieFileHandler
from movie_report import MovieReport
from rental_file_handler import RentalFileHandler
from rental_report import RentalReport
from kiosk_file_handler import KioskFileHandler


class App:

    def __init__(self):

        self.movie_handler = MovieFileHandler()
        self.rental_handler = RentalFileHandler()
        self.kiosk_handler = KioskFileHandler()

        self.movies = self.movie_handler.get_all_movies()
        self.rentals = self.rental_handler.get_all_rentals()
        self.kiosks = self.kiosk_handler.get_all_kiosks()

    def app_menu(self):
        while True:
            choice = Menu.menu_main()
            if choice == "1":
                self.manager_section()

            elif choice == "2":
                self.customer_section()
            elif choice == "3":
                print("Goodbye")
    def manager_work(self):
        while True:
            choice = Menu.manager_menu()
            if choice == "1":
                self.add_movie()
            elif choice == "2":
                self.remove_movie()
            elif choice == "3":
                self.edit_movie()
            elif choice == "4":
                self.return_movie()
            elif choice == "5":
                self.manage_kiosk()
            elif choice == "6":
                self.report_section()
            elif choice == "7":
                self.manage_customers()
            elif choice == "8":
                break
    def customer_work(self):
        while True:
            choice = Menu.customer_menu()
            if choice == "1":
                self.browse_movies()
            elif choice == "2":
                self.search_movies()
            elif choice == "3":
                self.rent_movie()
            elif choice == "4":
                self.return_movie()
            elif choice == "5":
                self.view_rental_history()
            elif choice == "6":
                break
    def report_work(self):
        while True:
            choice = Menu.report_menu()

            if choice == "1":
                RentalReport.daily_report(self.rentals)

            elif choice == "2":
                RentalReport.overdue(self.rentals)

            elif choice == "3":
                MovieReport.revenue_by_movie(self.movies, self.rentals)

            elif choice == "4":
                break

    def add_movie(self):
        
        movie = Movie(
            input("ID: "),
            input("Title: "),
            input("Genre: "),
            input("Price: "),
            input("Status: "),
            input("Location: "),
            input("Total Copies: "),
            input("Copies Available: ")
        )

        self.movies.append(movie)
        self.movie_handler.save_all_movies()
    def remove_movie(self):

        movie_id = input("Enter Movie ID to remove: ")

        self.movies = [m for m in self.movies if m.get_movie_id() != movie_id]

        self.movie_handler.save_all_movies()

    def edit_movie(self):

        movie_id = input("Enter Movie ID: ")

        for m in self.movies:
            if m.get_movie_id() == movie_id:

                m.set_movie_title(input("New Title: "))
                m.set_movie_genre(input("New Genre: "))
                m.set_rental_price(input("New Price: "))

                self.movie_handler.save_all_movies()
                print("Movie updated.")
                return

        print("Movie not found.")
    def rent_movie(self):

        movie_id = input("Movie ID: ")

        for m in self.movies:
            if m.get_movie_id() == movie_id and m.get_copies_available() > 0:

                m._copies_available -= 1

                rental = Rental(
                    str(len(self.rentals) + 1),
                    input("Email: "),
                    input("Name: "),
                    movie_id,
                    "2026-04-22",
                    "",
                    "Rented"
                )

                self.rentals.append(rental)

                self.movie_handler.save_all_movies()
                self.rental_handler.save_all_rentals()

                print("Rented successfully")
                return

        print("Movie not available")
    def return_movie(self):

        rental_id = input("Rental ID: ")

        for r in self.rentals:
            if r.rental_id == rental_id and r.status == "Rented":

                r.status = "Returned"

                for m in self.movies:
                    if m.get_movie_id() == r.movie_id:
                        m._copies_available += 1

                self.movie_handler.save_all_movies()
                self.rental_handler.save_all_rentals()

                print("Returned successfully")
                return

        print("Rental not found")




def main():
    app = App()
    app.run()
main()

    
