movies = [
    {"title": "Inception", "year": 2010, "rating": 8.8},
    {"title": "Up", "year": 2009, "rating": 8.3},
    {"title": "Alien", "year": 1979, "rating": 8.5},
]

# Task 1: Print the title of the first movie and the year of the last movie.
#
# Expected output:
# Inception
# 1979

print(movies[0]["title"])
print(movies[-1]["year"])

# Task 2: Print every movie in this format:
#
# Expected output:
# Inception (2010) - 8.8
# Up (2009) - 8.3
# Alien (1979) - 8.5

for movie in movies:
    print(f"{movie['title']} {movie['(year)']} - {movie['rating']}")

# Task 3: Ask the user for a title, a year (whole number) and a rating (decimal).
# Add the new movie to the list, then print all titles, each on its own line.
#
# Example inputs: Heat, 1995, 8.3
# Expected output:
# Inception
# Up
# Alien
# Heat

title = input("Enter title: ")
year = int(input("Enter year: "))
rating = float(input("Enter rating: "))

movies.append({
    "title": title,
    "year": year,
    "rating": rating,
})

for movie in movies:
    print(movie["title"])

# Task 4: Print the titles of all movies released before the year 2000.
#
# Expected output:
# Alien

for movie in movies:
    if movie["year"] < 2000:
        print(movie["title"])

# Task 5: Ask the user for a title. If the movie is in the list, print its year
# and rating. Otherwise print "Movie not found".
# The input should work regardless of uppercase letters and extra spaces.
#
# Example input: "  up "    Expected output: Year: 2009, Rating: 8.3
# Example input: "Jaws"     Expected output: Movie not found

title = input("Enter title: ").strip().lower()

for movie in movies:
    if movie["title"].lower() == title:
        print(f"Year: {movie['year']}, Rating: {movie['rating']}")
        break
else:
    print("Movie not found")    

# Task 6: Ask the user for a title and a new rating (decimal).
# Change that movie's rating in the list, then print the updated movie
# in the same format as Task 2. If the movie is not found, print "Movie not found".
#
# Example inputs: Up and 9.0
# Expected output:
# Up (2009) - 9.0

title = input("Enter title: ").strip().lower()

for movie in movies:
    if movie["title"].lower() == title:
        movie["rating"] = float(input("Enter new rating: ").strip())
        print(f"{movie['title']} ({movie['year']}) - {movie['rating']}")
        break
else:
    print("Movie not found")

# Task 7: Calculate the average rating of all movies and print it with 1 decimal.
#
# Expected output:
# Average rating: 8.5

total = 0
for movie in movies:
    total += movie["rating"]

if len(movies) > 0:
    average = total / len(movies)
    print(f"Average rating: {average:.1f}")
else:
    print("No ratings for calculate")    