movies = []
movies.append(input("Enter 1st movie name: "))
movies.append(input("Enter 2nd movie name: "))
movies.append(input("Enter 3rd movie name: "))
print(movies)
movies.append(input("Enter 4th movie you want to add: "))
print(movies)
mov_add = movies.append(input("Enter 5th movie you want to add at index 1: "))
movies.insert(1,mov_add)
print(movies)
remove_mov = input("Enter movie that you want to remove from this list: ")
if remove_mov in movies:
    movies.remove(remove_mov)
else:
    print("Movie not found")

print(movies)