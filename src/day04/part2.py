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


def process(input_data:list):

    full_barcode = ''.join(input_data)

    for idx, c in enumerate(full_barcode):
        front = full_barcode[:idx+1]
        back = full_barcode[idx+1:]
        back_set = set([b for b in back if b != '?'])
        
        q_list = [qdx for qdx, q in enumerate(front) if q == "?"]
        print(front, back, back_set, len(front))
        
        if len(q_list) == 0:
            if (check_pattern(full_barcode, front)):
                return front, len(front)
        else: 
            r = r_process(full_barcode, front, 0, q_list, back_set)
            if r:
                return r

    print(f'Failed to find a pattern: {full_barcode}')

def r_process(full_barcode: str, pattern: list, index: int, index_list: list, back_set: set) -> tuple:

    if len(index_list) == 0 or index == len(index_list) or len(back_set) == 0:
        print(pattern, index_list, back_set)
        if check_pattern(full_barcode, pattern):
            return pattern, len(pattern)
        return None
    
    buffer = list(pattern)

    for c in back_set:
        idx = index_list[index]
        buffer[idx] = c

        r = r_process(full_barcode, "".join(buffer), index + 1, index_list, back_set)
        if r:
            return r


    return None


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
