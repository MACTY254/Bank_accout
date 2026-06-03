# this program calculates paint job

def paint_job_calculator(wall_area, paint_price):
    num_of_ten_litre_cans = (wall_area * 0.092903) / 112
    labour_hours = 8 * (wall_area / 112)
    total_labour  = labour_hours *  350
    cost_of_paint = paint_price * num_of_ten_litre_cans
    cost_of_paint_job = cost_of_paint + total_labour

    return num_of_ten_litre_cans, labour_hours, total_labour, cost_of_paint, cost_of_paint_job

def main():
    wall_area = int(input("Enter the square feet of the wall:\t"))
    paint_price = int(input("Enter the price per 10 litre of paint:\t"))
    num_of_ten_litre_cans, labour_hours, total_labour, cost_of_paint, cost_of_paint_job = paint_job_calculator(wall_area, paint_price)
    print("The paint job details are as below")
    print(f"The number of cans required is: {num_of_ten_litre_cans}")
    print(f"The hours of labour required is : {labour_hours}")
    print(f"The cost of the paint is : {cost_of_paint:.2f}")
    print(f"The labour charges are: {total_labour:.2f}")
    print(f"The total cost of the paint job is {cost_of_paint_job:.2f}")

if __name__ == "__main__":
    main()