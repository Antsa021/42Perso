def ft_count_harvest_recursive(nb=None):
    firstCall = nb is None
    if nb is None:
        daysHarvest = int(input("Days until harvest: "))
        nb = daysHarvest
    if nb == 0:
        return
    ft_count_harvest_recursive(nb - 1)
    print("Day", nb)
    if firstCall:
        print("Harvest time!")
