#!/usr/bin/env python

import argparse, os, sys
import numpy as np
import re
from collections import defaultdict


def get_args():

    parser = argparse.ArgumentParser()
    parser.add_argument("input_filename", type=str, help="Input File")
    return vars(parser.parse_args())

def read_input(args:dict):

    input_filename = args.get("input_filename")

    if not input_filename:
        print(f'Missing input_filename argument')
        exit(1)

    if not os.path.exists(input_filename):
        print(f'Error, file does not exist: {input_filename}')

    if not os.path.isfile(input_filename):
        print(f'Error, provided filepath is not a file: {input_filename}')
        exit(1)

    input_filename = os.path.abspath(input_filename)

    data = list()

    with open(input_filename, 'r') as ifile:
        for row in ifile.readlines():
            data.append(row.strip())

    return data

"""

The second part requires us to re-arrange the provided program to provide the maximum distance. 
There are essentially two ways (off the top of my head) to do this, one being costly, the other rather efficient. 

Costly: 
In this idea, we track which position we are in, then we grab a set of available instructions in the program. 
For each of the set, we calculate the distance, and then select the maximum distance vector to travel. 
We then remove the selected instruction from the program list. 

Efficient: 
We can make this more efficient by ignoring the additional distance calculations. We simply rotate the repeating
waypoint pattern, because the farthest away will be the reverse ordering of the waypoint, starting at the origin. 
Then, we check if the program contains the furthest instruction, and pop it if it does or proceed to the next if not. 
We still need a distance calculation, but we won't need to calculate distances for every possible instruction, 
since the difference is inferred from its ordering. 

There may be a possible more efficient method than this, but this will get me started. 

"""

def process(input_data:list):

    total_distance = 0
    for program in input_data:
        total_distance += process_program(program)
    print()

    return total_distance

def process_program(program: str):

    waypoint_pattern = "roygbv"
    waypoint_pattern_size = len(waypoint_pattern)
    starting_point = 'r'

    print(f"\nProgram: {program}")

    distance_vector = list()
    index = 0
    total_distance = 0

    program_dict = dict()
    for c in waypoint_pattern:
        program_dict[c] = 0
    for c in program:
        program_dict[c] += 1

    reordered_program = []

    while len(reordered_program) < len(program):

        reordered_waypoints = ''.join([waypoint_pattern[(index - c + waypoint_pattern_size) % waypoint_pattern_size] for c in range(waypoint_pattern_size)])

        for inst in reordered_waypoints:

            if program_dict[inst] > 0:

                program_dict[inst] -= 1

                waypoint_index = waypoint_pattern.find(inst)
                waypoint_distance = waypoint_index - index
                leg_distance = waypoint_distance if waypoint_distance > 0 else waypoint_distance + waypoint_pattern_size
                index = (index + leg_distance) % waypoint_pattern_size
                total_distance += leg_distance
                reordered_program.append(inst)
                break

    print(f"Reordered program: {''.join(reordered_program)}")

    print(f"Total Distance: {total_distance}")
    return total_distance



def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    print(f'Result: {result}')




if __name__ == "__main__":
    main()
