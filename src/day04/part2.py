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

    pattern_indexes = set([idx+1 for idx in range(len(full_barcode))])

    for idx, color_set in tqdm(enumerate(color_set_list), desc="Finding index sets", total=len(color_set_list)):
        buffer_set = set()
        for color in color_set:
            for pattern_length in pattern_indexes:
                fail_flag = False
                for jdx in range(len(full_barcode) // pattern_length + 1):
                    index = idx + jdx * pattern_length
                    if index >= len(full_barcode):
                        break
                    c = full_barcode[index]
                    if c != "?" and color != c:
                        fail_flag = True
                        break
                if not fail_flag:
                    buffer_set.add(pattern_length)
                
        pattern_indexes = pattern_indexes.intersection(buffer_set)
        if len(pattern_indexes) <= 1:
            break
        #print(idx, sorted(pattern_indexes))
        #print(f' -- {buffer_set}')

    return min(pattern_indexes)


def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    if result:
        print(f'Result: {result}')




if __name__ == "__main__":
    main()
