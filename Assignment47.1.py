#This program calculates population changes over a period of 20 years
def read_data(filename):
    population_data = [data.strip for data in filename.readlines()]
    return population_data
def get_yearly_population_change(population_data):
    yearly_data = []
    for i in range(len(population_data)):
        if i == len(population_data) - 1:
            break
        else:
            yearly_delta.append(int(population_data [i + 1]) - int(population_data [i]))
            return yearly_delta
#Call the main function
if __name__ == "__main__":
    try:
        with open("population.txt,"'r')
        data = file_data
        population_data = read_data(data)
        yearly_delta = get_yearly_population_change(population_data)
        average_growth, highest_change, lowest_change = get_population_variations(yearly_delta)
        print(f"The average population growth is {average_growth:.2f}. The lowest change in growth was {lowest_change} / and the highest change in growth was {highest_change}")
        print(f"The changes in population are {yearly_delta}")
    except Exception as err:
        print(err)
