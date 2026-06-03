#This program writes data into a file
def write_poem():
    poem = '''  In the wintry temperatures of hokkaido
                A cold bizzards blows with a strange howl
                Competing with the howl of the night owl
                But the residents have no choice but to continue with their toil
                For winnter shall last 3 months and the beautiful warm spring will come around
            '''    

            
    input_file = open(r"writepoem.txt", 'w')
    input_file.write(poem)
    input_file.close()
def write_poem2():
    input_file = open("writepoem2.txt",'w')
    input_file.write("In the wintry temperatures of hokkaido\n")
    input_file.write("Acold bizzards blows with astrsnge howl\n")
    input_file.write("Competing with the howl of night owl\n")
    input_file.write("But the  residents have no choice but to continue with their toil\n")
    input_file.write("For the winter shall last 3 months and the beautiful warm spring will come around\n")
    input_file.close()



if __name__=="__main__":
    write_poem()
    write_poem2()
    