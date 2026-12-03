#Monty Hall Simulation - Probability and Statistics
#Anjali Vallabhaneni ajv6262 
#Fall 2026
#
# Simulates the Monty Hall problem, where a player chooses one of three doors, 
# behind one of which is a car (the prize) and behind the others are nothing. 
# After the player makes their choice, the host opens one of the remaining doors (not the players choice or the car). 
# The player then has the option to either stay with their original choice or switch to the other unopened door. 
# This simulation allows the user to run multiple trials and see the outcomes based on their decision to switch or stay.
# The goal is to ultimately determin whether switching or staying yields a higher probability of winning the car.

import random
import csv

#all possible doors
alldoors = [1,2,3]
print("Monty Hall Simulation: ")

runs=int(input("How many times do you want to run the simulation? "))
runs_final=int(runs)
action=input("Do you want to switch or stay? (s for switch, t for stay): ")

switch_wins=0
stay_wins=0


while(runs > 0):
    runs -=1
    #choose dor with car
    car_door=random.choice(alldoors)
    #players door choice
    choosen_door= random.choice(alldoors)
    #doors left after player choice and car door
    leftover_doors = [door for door in alldoors if door != choosen_door and door != car_door]
    #a door that is opened by the host; not the door with the car and not the door chosen by the player
    opened_door = random.choice(leftover_doors)

    if(action == "s"):
        #switch to left over door
        final_door = [d for d in alldoors if d != choosen_door and d != opened_door]
        if(final_door == car_door):
            switch_wins +=1
    elif(action == "t"):
        #keep current door
        final_door = choosen_door
        if(final_door == car_door):
            stay_wins +=1

if(action == "s"):
    print("Switch wins: ", switch_wins)
    print("Switch win percentage: ", (switch_wins/runs_final)*100)
elif(action == "t"):
    print("Stay wins: ", stay_wins)
    print("Stay win percentage: ", (stay_wins/runs_final)*100)


