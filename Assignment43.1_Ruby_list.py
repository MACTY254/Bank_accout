#This program determines whether Ruby is in a name list
def name_list():
    names = ["John", "Mark", "", "Jane", "Max"]
    if "Ruby" in names:
        print("Hello Ruby")
    else:
        print("No Ruby")
if __name__ == "__main__":
    name_list()
