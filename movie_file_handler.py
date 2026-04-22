from movie import Movie


class MovieFileHandler:
    def __init__(self):
        self._movies = []

    def get_all_movies(self):
        self._movies = []


        with open("movies.txt","r") as in_file:
            for line in in_file:
                line = line.strip()
                parts = line.split('#')
                if len(parts) == 8:
                    movie = Movie(parts[0],parts[1],parts[2],parts[3],parts[4],parts[5],parts[6],parts[7])

                self._movies.append(movie)
            else:
                print("Invalid Menu")
        return self._movies
    
    def save_all_movies(self):
        with open("movies.txt", "w") as out_file:
            for movie in self._movies: ## lower case file
                out_file.write(f"{self._movie_id}\t{self._movie_title}\t{self._movie_genre}\t{self._rental_price}\t{self._availability_status}\t{self._kiosk_location}\t{self._total_copies}\t{self._get_copies_avialable}")
    
    def fast_find_movie(self, search_val):

    
        self._movies.sort(key=lambda m: m.get_movie_title().lower())

        low = 0
        high = len(self._movies) - 1

        while low <= high:

            mid = (low + high) // 2  # integer division

            mid_title = self._movies[mid].get_movie_title().lower()
            search_val = search_val.lower()

            if mid_title == search_val:
                return mid

            elif mid_title < search_val:
                low = mid + 1

            else:
                high = mid - 1

        return -1
