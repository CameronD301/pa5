class Rental:
    def __init__(self,rental_id,email,name,movie_id,rent_date,return_date,status):

        self._rental_id = rental_id
        self._rental_email = email
        self._rental_name = name
        self._movie_id = movie_id
        self._rent_date = rent_date
        self._return_date = return_date 
        self._availability_status = status == "True"


###Checkkkkkk
    def get_rental_id(self,rental_id):
        return rental_id
    def set_rental_id(self,rental_id):
        self._rental_id = rental_id
    def get_rental_email(self,email):
        return email
    def set_rental_email(self,email):
        self._rental_email = email
    def get_rental_name(self,name):
        return name
    def set_rental_name(self,name):
        self._rental_name = name
    def get_movie_id(self,movie_id):
        return movie_id
    def set_movie_id(self,movie_id):
        self._movie_id = movie_id
    def get_rent_date(self,rent_date):
        return rent_date
    def set_rent_date(self,rent_date):
        self._rent_date = rent_date
    def get_return_date(self,return_date):
        return return_date
    def get_availability_status(self,status):
        return status
    def set_availability_status(self,status):
        self._availability_status = status

    def to_file(self):
        return f"{self._rental_id}#{self._rental_email}#{self._rental_name}#{self._movie_id}#{self._rent_date}#{self._return_date}#{self._availability_status}"
    def __str__(self):
        return f"{self._rental_id}\t{self._rental_email}\t{self._rental_name}\t{self._movie_id}\t{self._rent_date}\t{self._return_date}\t{self._availability_status}"
    
