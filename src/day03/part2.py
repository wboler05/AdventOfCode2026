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

    M_CW = np.array([[0, 1],[-1, 0]])
    M_CCW =  np.array([[0, -1],[1, 0]])

    def rotate_cw(x:np.ndarray):
        return np.matmul(M_CW, x.reshape(-1, 1)).flatten()

    def rotate_ccw(x:np.ndarray):
        return np.matmul(M_CCW, x.reshape(-1, 1)).flatten()

    #print(f'N: {N}')

    for idx in range(tree_hash_length):
        i_entry = np.array(tree_hash_list[idx])
        #print(f'idx: {idx}')

        for jdx in range(idx+1, tree_hash_length):
            #print(f" - {jdx}")
            j_entry = np.array(tree_hash_list[jdx])

            v = j_entry - i_entry

            # Check Clockwise
            v_cw = rotate_cw(v)
            x_cw = i_entry + v_cw
            y_cw = j_entry + v_cw

            if tuple(x_cw) in tree_hash and tuple(y_cw) in tree_hash:
                square_hash.add(tuple(sorted([tuple(i_entry), tuple(j_entry), tuple(x_cw), tuple(y_cw)])))
            
            '''
            v_ccw = rotate_ccw(v)
            x_ccw = i_entry + v_ccw
            y_ccw = j_entry + v_ccw

            if tuple(x_ccw) in tree_hash and tuple(y_ccw) in tree_hash:
                square_hash.add(tuple(sorted([tuple(i_entry), tuple(j_entry), tuple(x_ccw), tuple(y_ccw)])))
            '''

    square_count_check = len(square_hash)

    if square_count is not None:
        print(f'Expected: {square_count}, Detected: {square_count_check}')
        if square_count != square_count_check:
            print(grid)
            for s in square_hash:
                print(f' - : {s}')
            exit()
    else:
        print(f'Square Count: {square_count_check}')


def euclidiean_sqr_distance(l_vec:np.ndarray, r_vec:np.ndarray):
    dist = np.sum(np.power(l_vec - r_vec, 2))
    return dist

def corner_distance_check(l_vec, r_vec, l_corner, r_corner):

    print(l_vec, r_vec, l_corner, r_corner)

    dist1 = euclidiean_sqr_distance(l_vec, l_corner)
    dist2 = euclidiean_sqr_distance(r_vec, r_corner) 
    if dist1 != dist2:
        print(dist1, dist2)
        return False

    dist1 = euclidiean_sqr_distance(l_vec, r_vec) 
    dist2 = euclidiean_sqr_distance(l_corner, r_corner)
    if dist1 != dist2:
        print(dist1, dist2)
        return False

    dist1 = euclidiean_sqr_distance(l_vec, r_corner)
    dist2 = euclidiean_sqr_distance(r_vec, l_corner)
    if dist1 != dist2:
        print(dist1, dist2)
        return False

    #dist1 = euclidiean_sqr_distance(l_vec, r_corner)
    #dist2 = euclidiean_sqr_distance(r_corner, l_corner)
    #if dist1 != dist2:
    #    print(dist1, dist2)
    #    return False

    return True


def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    if result:
        print(f'Result: {result}')




if __name__ == "__main__":
    main()
