# This program generates 100 radom numbers  between 1 and 10. it also stores the frequency of each number generated in a dictionary
import random
# Create a dictionaries to store frequencies
frequency = {}
def generate_random_numbers():
    for i in range(100):
        num = random.randint(1, 10)
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1
    #Sort by key
    for key in sorted(frequency.keys()):
        print(f"The number {key} has occured {frequency[key]} times")
    print(frequency)
    dic_keys = list(frequency.keys())
    dic_keys.sort()
    sorted_dictionary = {key:frequency[key] for key in dic_keys}
    print(sorted_dictionary)
    
if __name__ == "__main__":
    generate_random_numbers()
            
