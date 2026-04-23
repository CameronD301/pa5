class MovieReport:
    def __init__(self,movies, rentals):
        self._movies = movies
        self._rentals = rentals

    def print_all_movies(self): 
        for movie in self._movies:
            print(movie)

    def copies_available(self):
        for m in self._movies:
            if m.get_copies_available()> 0 :
                print(m)
   

    def most_popular_movies(movies, rentals): ####

        count = {}

        for r in rentals:
            if r.movie_id in count:
                count[r.movie_id] += 1
            else:
                count[r.movie_id] = 1

        sorted_movies = sorted(count.items(), key=lambda x: x[1], reverse=True)

        print("\nMost Popular Movies:")

        for movie_id, total in sorted_movies:
            for m in movies:
                if m.get_movie_id() == movie_id:
                    print(m.get_movie_title(), "-", total, "rentals")

    def revenue_by_movie(movies, rentals):

        movies.sort(key=lambda m: m.get_movie_id())

        if len(movies) == 0:
            print("No movies available")
            return

        curr_id = movies[0].get_movie_id()
        curr_title = movies[0].get_movie_title()
        price = movies[0].get_rental_price()

        count = 0

       
        for r in rentals:
            if r.movie_id == curr_id:
                count += 1

        total_revenue = price * count

        for i in range(1, len(movies)):

            m = movies[i]

            if curr_id == m.get_movie_id():
                continue

            print(f"{curr_title} generated revenue: ${total_revenue:.2f}")

            curr_id = m.get_movie_id()
            curr_title = m.get_movie_title()
            price = m.get_rental_price()

            count = 0

            for r in rentals:
                if r.movie_id == curr_id:
                    count += 1

            total_revenue = price * count

        print(f"{curr_title} generated revenue: ${total_revenue:.2f}")


                