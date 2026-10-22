def ft_count_harvest_iterative():
    DaysHarvest = int(input("Days until harvest: "))
    for Days in range(1, DaysHarvest + 1):
        print("Day", Days)
    print("Harvest time!")
