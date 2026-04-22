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

        self.manager.add_movie()
        self.customer.rent_movie()

    choice = Menu.menu_main()
    if choice == "1":
        self.manager_section()
    elif choice == "2":
        self.customer_section()
    elif choice == "3":
        print("Goodbye")

    choice = Menu.manager_menu()
    choice = Menu.customer_menu()
    choice = Menu.report_menu()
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

    
