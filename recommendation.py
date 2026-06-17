movies = {
    "action": ["Avengers", "Batman", "John Wick"],
    "comedy": ["Jumanji", "Free Guy", "The Mask"],
    "romance": ["Titanic", "The Notebook", "La La Land"]
}

print("Movie Recommendation System")
print("Available genres: action, comedy, romance")

genre = input("Enter your favorite genre: ").lower()

if genre in movies:
    print("\nRecommended Movies:")
    for movie in movies[genre]:
        print("-", movie)
else:
    print("Sorry, genre not found.")