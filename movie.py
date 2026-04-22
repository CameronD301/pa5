class Movie:
    def __init__(self,movie_id,title,genre,rental,status,location,copies,available):

        self._movie_id = movie_id
        self._movie_title = title
        self._movie_genre = genre
        self._rental_price = float(rental)
        self._availability_status = status == "True"
        self._kiosk_location = location
        self._total_copies = int(copies) # seperate into two functions??
        self._copies_available = available
    
###Checkkkkkk do you need
    def get_movie_id(self):
        return self._movie_id
    def set_movie_id(self,movie_id):
        self._movie_id = movie_id
    def get_movie_title(self,):
        return self._movie_title
    def set_movie_title(self,title):
        self._movie_title = title
    def get_movie_genre(self):
        return self._movie_genre
    def set_movie_genre(self,genre):
        self._movie_genre = genre
    def get_rental_price(self):
        return self._rental_price
    def set_rental_price(self,rental):
        self._rental_price = float(rental)
    def get_availability_status(self):
        return self._availability_status
    def set_availability_status(self,status):
        self._availability_status = status
    def get_kiosk_location(self):
        return self._kiosk_location
    def set_kiosk_location(self,location):
        self._kiosk_location = location
    def get_total_copies(self):
        return self._total_copies
    def set_total_copies(self, copies):
        self._total_copies = copies
    def get_copies_avialable(self):
        return self._copies_available
    def set_copies_avialable(self,available):
        self._copies_available = available

    def to_file(self):## cob= availabel
        return f"{self._movie_id}#{self._movie_title}#{self._movie_genre}#{self._rental_price}#{self._availability_status}#{self._kiosk_location}#{self._total_copies}"
    def __str__(self):
        return f"{self._movie_id}\t{self._movie_title}\t{self._movie_genre}\t{self._rental_price}\t{self._availability_status}\t{self._kiosk_location}\t{self._total_copies}"
    
