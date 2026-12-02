#!/usr/bin/env python

import argparse, os, sys
import numpy as np
import re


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
    print(f"Waypoint Size: {waypoint_pattern_size}")

    distance_vector = list()
    index = 0
    total_distance = 0

    for inst in program:

        waypoint_index = waypoint_pattern.find(inst)
        waypoint_distance = waypoint_index - index
        leg_distance = waypoint_distance if waypoint_distance > 0 else waypoint_distance + waypoint_pattern_size
        index = (index + leg_distance) % waypoint_pattern_size
        total_distance += leg_distance

        print(f"Instruction: {inst}, Index Distance: {waypoint_distance}, Leg Distance: {leg_distance}, Tracking Index: {index}")

    print(f"Total Distance: {total_distance}")
    return total_distance



def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    print(f'Result: {result}')




if __name__ == "__main__":
    main()
