#This program calculates population increase for last 19 years
def population_calculator():
    populations = []
    #Open a file in read mode
    with open("population.txt",'r') as file:
        for line in file:
            populations.append(int(line.strip()))
            #Calulatate year to year changes
        changes = []
        for i in range(len(populations)):
            if i == len(populations) - 1:
                break
            else:
                changes.append(populations[i + 1] -  populations[i])
        #Get the average change
        average_change = sum(changes) / len(changes)
        #Find the greatest and smallest population increase
        max_increase = max(changes)
        min_increase = min(changes)
        #Find the corresponding years
        index_max_increase = changes.index(max_increase) + 1
        index_min_increase = changes.index(min_increase) + 1
        year_max = 1950 + index_max_increase 
        year_min = 1950 + index_min_increase
        #Display results
        print(f"The average annual change in population is : {average_change:.2f}")
        print(f"The greatest increase in population is : {max_increase} in {year_max}")
        print(f"The smallest increase in population is : {min_increase} in {year_min}")
#Call main function
if __name__ == "__main__":
    population_calculator()


