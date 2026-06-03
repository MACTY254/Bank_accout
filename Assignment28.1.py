import math
def main():
    SQFT_TO_SQM = 0.092903
    AREA_PER_10_LITRES = 112
    HOURS_PER_10_LITRES = 8
    LABOUR_RATE = 350
    #Get inputs
    wall_sqft = float(input(" Enter wall area in(square feet):\t"))
    price_per_10_litres = int(input("Enter the price per 10 litres of paint:\t"))
    #convert to square metres
    wall_sqm = wall_sqft * SQFT_TO_SQM
    #Calculate how many 10 litre cans are needed
    numb_of_cans = math.ceil (wall_sqm / AREA_PER_10_LITRES)
    paint_cost = numb_of_cans * price_per_10_litres
    labour_cost = numb_of_cans * 8
    #Calculate hours of labour
    labour_hours = numb_of_cans * HOURS_PER_10_LITRES
    total_cost = paint_cost + labour_cost
    # Show results
    print("\nPaint job Summary")
    print(".....................")
    print(f"10 litre cans needed: {numb_of_cans}")
    print(f"Labour hours needed: {labour_hours}")
    print(f"Cost of paint: {paint_cost:.2f}")
    print(f"Labour cost: {labour_cost:.2f}")
    print(f"Total cost: {total_cost:.2f}")
if __name__=="__main__":
    main()





    