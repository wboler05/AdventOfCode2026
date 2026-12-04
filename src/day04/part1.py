#!/usr/bin/env python

import argparse, os, sys
import numpy as np
import re
from collections import defaultdict, deque
from tqdm import tqdm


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

    total_instructions_required = 0
    for row in tqdm(input_data, desc='Total barcodes'):
        total_instructions_required += process_row(row)

    return total_instructions_required


def process_row(row: str):

    instruction_set = set('roygbv')
    instruction_set = list(instruction_set.intersection(set(row)))
    
    # Special case, only row of ???...
    if len(instruction_set) == 0:
        instruction_set = set('roygbv')

    print(row, instruction_set)

    r = r_check_pattern(row, [], instruction_set)

    if r:
        pattern, pattern_length = r
        print(f'Row: {row}, Pattern: {pattern}, Length: {pattern_length}')
        return pattern_length
    else:
        print(f'Row: {row}, Pattern: N/A, Length: None')
        print(' - Error')
        return 0


def r_check_pattern(row: str, pattern: list, frontier: list) -> tuple:
    
    if len(pattern) > len(row):
        return None
    
    if check_pattern(row, pattern):
        return pattern, len(pattern)

    for f in frontier:
        new_pattern = pattern + [f]
        if check_pattern(row, new_pattern):
            return new_pattern, len(new_pattern)

    new_frontier = deque(frontier)
    assignments = list()

    while len(new_frontier) > 0:
        f = new_frontier.popleft()
        r = r_check_pattern(row, pattern + [f], frontier)
        if r:
            assignments.append(r)

    if len(assignments) == 0:
        return None
    elif len(assignments) == 1:
        return assignments[0]

    s_assignments = sorted(assignments, key= lambda r: r[1])

    return s_assignments[0]
    

def check_pattern(row:str, pattern: list):

    #print(pattern)
    #if len(pattern) == len(row):
    #    exit()

    pattern_length = len(pattern)
    if pattern_length == 0 or pattern_length > len(row):
        return False

    for idx, c in enumerate(row):
        p = pattern[idx % pattern_length]

        if c != '?' and c != p:
            return False
    
    return True


def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    if result:
        print(f'Result: {result}')




if __name__ == "__main__":
    main()
