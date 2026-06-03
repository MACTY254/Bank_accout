#This program displays the country and the number of times the country has won world cup
def list_of_world_cup_winners():
    winners = ['Uruguay', 'Italy', 'Brazil', 'Brazil', 'West Germany', 'Brazil', 'France', 'Brazil', 'Ttaly', 'Spain', 'Germany', 'France', 'Argentina']
    #Ask the user to enter country name
    country = input("Enter name of the country: ")
    #Count how many times the country name appears on the list
    #win_count = winners.count(country)
    win_count = 0
    for country_name in winners:
        if country == country_name:
            win_count += 1
        else:
            pass
    
    #Display the results
    print(f"The winning country is {country} that has won the world cup {win_count} times(s).")
#Call the function
if __name__ == "__main__":
    list_of_world_cup_winners()