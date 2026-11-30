# Objective: Count the houses located inside a rectangular search area (edges included).

abs_min = int(input())
abs_max = int(input())
ord_min = int(input())
ord_max = int(input())
house_number = int(input())
nb_houses_in_zone = 0

for _ in range(house_number):
    house_position_x = int(input())
    house_position_y = int(input())
    if abs_min <= house_position_x <= abs_max and ord_min <= house_position_y <= ord_max:
        nb_houses_in_zone = nb_houses_in_zone + 1

print(nb_houses_in_zone)