#!/usr/bin/env python

import argparse, os, sys
import numpy as np
import re
from collections import defaultdict, deque
from tqdm import tqdm
import time

from multiprocessing import Pool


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


def process(input_data: list):

    full_barcode = ''.join(input_data)
    instruction_set = set([c for c in full_barcode if c != '?'])

    color_set_list = []
    for c in full_barcode:
        if c == '?':
            color_set_list.append(instruction_set)
        else:
            color_set_list.append({c})

    pattern_set_counts = list()

    for idx, color_set in tqdm(enumerate(color_set_list), desc="Finding index sets", total=len(color_set_list)):
        pattern_set_counts.append({})
        for color in color_set:
            pattern_set_counts[idx][color] = set()
            for pattern_length in range(1, len(full_barcode)+1):
                fail_flag = False
                for jdx in range(len(full_barcode) // pattern_length + 1):
                    index = idx + jdx * pattern_length
                    #print(idx, color, pattern_length, jdx, index)
                    if index >= len(full_barcode):
                        break
                    c = full_barcode[index]
                    if c != "?" and color != c:
                        fail_flag = True
                        break
                if not fail_flag:
                    pattern_set_counts[idx][color].add(pattern_length)



    buffer = None
    flat_vec = list()
    for idx, row in enumerate(pattern_set_counts):
        #print(len(row))
        set_options = list()
        for color, index_set in row.items():
            print(f' - : {idx}, {color}, {set(index_set)}')

            flat_vec.append([idx, color, index_set])

            #if not buffer:
            #    buffer = set(index_set)

            #set_options.append(buffer.intersection(index_set))
            #print(f' -- {set_options[-1]}')
        print()

    #exit()
    print('\n\nChange: \n')

    change_flag = True
    while change_flag:
        change_flag = False

        for idx, i_row in enumerate(pattern_set_counts):
            if len(i_row) > 1:
                continue

            for i_color, i_index_set in i_row.items():

                for jdx in range(idx + 1, len(pattern_set_counts)+ idx):
                    j_row = pattern_set_counts[jdx % len(pattern_set_counts)]

                    for j_color, j_index_set in j_row.items():
                        intersection = i_index_set.intersection(j_index_set)
                        print(idx, jdx, intersection)
                        if intersection != j_index_set:
                            j_row[j_color] = intersection
                            change_flag = True
                            print('Change true')

            



    min_pattern_size = None
    fail_flag = False
    for idx, row in enumerate(pattern_set_counts):
        #print(len(row))
        set_options = list()
        for color, index_set in row.items():
            #print(f' - : {idx}, {color}, {set(index_set)}')
            min_index = min(index_set)
            set_options.append((color, min_index))

        set_options = sorted(set_options, key= lambda x : x[1])
        min_set_option = set_options[0]
        print(idx, min_set_option)
        if not min_pattern_size:
            min_pattern_size = min_set_option[1]
        else:
            if min_pattern_size != min_set_option[1]:
                fail_flag = True

    
    if not fail_flag and min_pattern_size is not None:
        return min_pattern_size
    
    return "Failed to find a min pattern size"
        
        
                
                
            


'''


def process(input_data:list):

    full_barcode = ''.join(input_data)
    instruction_set = set([c for c in full_barcode if c != '?'])

    color_set_list = []
    for c in full_barcode:
        if c == '?':
            color_set_list.append(instruction_set)
        else: 
            color_set_list.append({c})
    

    print(f'Start: {list(full_barcode)}')
    r = solve_all(full_barcode, color_set_list, 0, len(full_barcode))
    exit()

def solve_all(full_barcode: str, color_set_list: list, begin_index, end_index):

    m = (end_index - begin_index) // 2
    if m == 0:
        print(f'Begin: {begin_index}, End: {end_index}, color_set: {color_set_list[begin_index]}')
        return [ color_set_list[begin_index] ]

    left = solve_all(full_barcode, color_set_list, begin_index, begin_index + m)

    for pattern_set in left:
        for pattern in pattern_set:
            if check_pattern(full_barcode, pattern):
                return [ pattern ]

    right = solve_all(full_barcode, color_set_list, begin_index + m, end_index)

    r_list = list()

    for l_pattern_set in left:
        for l_pattern in l_pattern_set:
            for r_pattern_set in right:
                for r_pattern in r_pattern_set:
                    new_pattern = l_pattern + r_pattern
                    if check_pattern(full_barcode, new_pattern):
                        return [ new_pattern ]
                    r_list.append(new_pattern)

    return r_list



    #print(begin_index, left, end_index, right)

'''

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
