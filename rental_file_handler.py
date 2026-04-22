from datetime import datetime
from rental import Rental

class RentalFileHandler:
    def get_all_rentals(self):
        with open("rentals.txt","r") as in_file:
            for line in in_file:
                line = line.strip()
                parts = line.split('#')
                Rentals = Rental(int(parts[0]), parts[1],parts[2],parts[3],parts[4])
                Rentals = {"rental_id": int(parts[0]), "email": parts[1],"name": parts[2],"movie_id": parts[3],"rent_date": parts[4],"return_date": parts[5], "avialibility_status": parts[5]}

                self._rentals.append(Rentals)
    
    def save_all_rentals(self):
        with open("rentals.txt", "w") as out_file:
            for rental in self._rentals: ## lower case file
                out_file.write(rental.to_file() + "\n")
    


    def rent_movie(self, movie_id, customer_email, customer_name):

        for movie in self.movies:
            if movie.get_movie_id() == movie_id:

                if movie.get_copies_available() > 0:

                    movie._copies_available -= 1

                    rental = Rental(
                        rental_id=str(len(self.rentals) + 1),
                        email=customer_email,
                        name=customer_name,
                        movie_id=movie_id,
                        rental_date=datetime.now().strftime("%Y-%m-%d"),
                        return_date="",
                        status="Rented"
                    )

                    self.rentals.append(rental)

                    self.movie_handler.save_all_movies()
                    self.rental_handler.save_all_rentals()

                    print("Movie rented successfully!")
                    return

        print("Movie not available.") 

    def return_movie(self, rental_id):

        for rental in self.rentals:
            if rental.rental_id == rental_id and rental.status == "Rented":

                rental.status = "Returned"
                rental.return_date = datetime.now().strftime("%Y-%m-%d")

                for movie in self.movies:
                    if movie.get_movie_id() == rental.movie_id:
                        movie._copies_available += 1

                self.movie_handler.save_all_movies()
                self.rental_handler.save_all_rentals()

                print("Movie returned successfully!")
                return

        print("Rental not found.")
