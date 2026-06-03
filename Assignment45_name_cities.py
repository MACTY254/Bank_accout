#This program finds the city with the longest name and the shortest name and display respective name of the city
def longest_city_name():
    cities = ['Nairobi', 'Antananarivo', 'New York', 'Berlin', 'Tokyo', 'New Delhi', 'Singapore','Hon ChinMinh', 'Guatamela', 'Kosovo', 'Bercelona', 'London', 'Kigali', 'Bepu', 'Seol', 'Pyongyang', 'Peru', 'Luxenborg', 'Cairo', 'Beirut', 'Kabul' ]
    length_of_city = [len(city) for city in cities]
    print("Length_of_names")
    longest_city_name = max(length_of_city)
    smaller_city = min(length_of_city)
    index_of_longest_city = length_of_city.index(longest_city_name)
    index_of_smaller_city = length_of_city.index(smaller_city)
    longest_city_result = cities[index_of_longest_city]
    smaller_city_result = cities[index_of_smaller_city]
    print(f"The longest city is {longest_city_result} and the smallest city is {smaller_city_result}")
if __name__ == "__main__":
    longest_city_name()


