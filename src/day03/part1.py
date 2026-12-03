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


def process(input_data:list):

    grid_assignment_list = parse_grids(input_data)

    for grid, square_count in grid_assignment_list:
        assess_squares(grid, square_count)



def parse_grids(input_data: list):
    
    grid_assigment_list = list()

    num_pattern = r"^(?P<num>[\d]+)"

    buffer = list()
    square_count = None

    for row in input_data:
        if row.strip() == '':
            grid_assigment_list.append((np.array(buffer), square_count))
            square_count = None
            buffer = list()
            continue

        m = re.match(num_pattern, row)
        if m:
            square_count = int(m.group("num"))
            continue

        buffer.append(np.array([r for r in row]))

    grid_assigment_list.append((np.array(buffer), square_count))
    return grid_assigment_list



def assess_squares(grid: np.ndarray, square_count:int):
    
    N = grid.shape[0]

    tree_hash = set()

    for row_id in range(N):
        for col_id in range(N):
            if grid[row_id][col_id] == "#":
                tree_hash.add((row_id, col_id))

    tree_hash_length = len(tree_hash)
    tree_hash_list = list(tree_hash)

    square_count_check = 0
    
    square_hash = set()


    for idx in range(tree_hash_length):
        l_entry = tree_hash_list[idx]

        for jdx in range(idx+1, tree_hash_length):
            r_entry = tree_hash_list[jdx]

            if l_entry[0] == r_entry[0]:
                continue
            if l_entry[1] == r_entry[1]:
                continue

            l_corner = (r_entry[0], l_entry[1])
            r_corner = (l_entry[0], r_entry[1])

            if l_corner in tree_hash and r_corner in tree_hash:

                dist = np.abs(np.array(l_entry) - np.array(r_entry))

                if (dist[0] == dist[1]):

                    #print(l_entry, l_corner, r_entry, r_corner)
                    #print(f' - {dist}')

                    square_count_check += 1

    square_count_check = square_count_check // 2
    #print(grid)
    #print(tree_hash)

    if square_count is not None:
        print(f'Expected: {square_count}, Detected: {square_count_check}')
    else:
        print(f'Square Count: {square_count_check}')


def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    if result:
        print(f'Result: {result}')




if __name__ == "__main__":
    main()
