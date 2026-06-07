# Ethan Greeley
# Student ID: 10372841
# Assignment 3 Complex Data structures


### Function to obtain name and student ID information
def get_name_and_student_id(data):
    
    full_name = data["name"]
    first_name = full_name.split()[0]
    student_id = data["student ID"]

    print1 = f"My name is {full_name}, but you can call me Sir {first_name}"
    print2 = f"My student ID is {student_id}."

    return f"{print1}\n{print2}"

### Function to obtain pizza topping information
def get_pizza_toppings(data):

    print3 = ["My favourite pizza toppings are:"]
    for topping in data ["pizza toppings"]:
        print3.append(f' - {topping}')

    return "\n".join(print3)

### Function to add pizza toppings
def add_pizza_toppings(data, toppings):

    for topping in toppings:
        data["pizza toppings"].append(topping)

    data["pizza toppings"].sort()
    data["pizza toppings"] = [t.lower() for t in data["pizza toppings"]]
    
    return 

### Function to get movie genres
def get_movie_genres(data):

    genres = [movie["genre"] for movie in data["movies"]]

    if len(genres)>1:
        genres2 = ", ".join(genres[:-1]) + ", and " + genres[-1]

    else:
        genres2 = genres[0]

    return f"I like to watch {genres2} movies."

### Function to get movie titles
def get_movie_titles(movie_list):

    titles = [movie["title"].title() for movie in movie_list]

    if len(titles)>1:
        titles2 = ", ".join(titles[:-1]) + ", and " + titles[-1]

    else:
        titles2 = titles[0]

    return f"Some of my favourite movies are {titles2}!"

### Function to add movie to the list
def add_movie(data, title, genre):
    
    data["movies"].append({"title": title, "genre": genre})

    return

def main():
    ### Complex Data Structure
    myinfo = {
        "name":"Ethan Greeley",
        "student ID":10372841,
        "pizza toppings":["PEPPERONI","BACON","CHEESE"],
        "movies":[{"title": "donnie darko", "genre": "psychological horror"},
                  {"title": "the machinist", "genre": "thriller"},
        ]
    }

    ### Start by printing the student information
    print(get_name_and_student_id(myinfo))
    ### Next, print the favourite pizza toppings as a bullet point list in all caps
    print(get_pizza_toppings(myinfo))
    ### Then, store new toppings to be called later
    new_toppings = ("green peppers", "onions")
    ### Call the function to add the new toppings to the "pizza toppings" list
    add_pizza_toppings(myinfo, new_toppings)
    ### Then, print the new list of pizza toppings as a bullet point list, this time in alphabetical order and lowercase
    print(get_pizza_toppings(myinfo))
    ### Next, we call the function to add a movie to our dictionary, "title": "Interstellar", "genre": "fantasy"
    add_movie(myinfo, "eyes wide shut", "drama")
    ### Finally, we print the genres from our dictionary
    print(get_movie_genres(myinfo))
    ### Then, we print the movies from our dictionary
    print(get_movie_titles(myinfo["movies"]))

if __name__ == "__main__":
    main()