#!/usr/bin/env python

import argparse, os, sys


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

    import numpy as np

    id_list = np.array([int(d) for d in input_data])

    id_set, id_count = np.unique(id_list, return_counts=True)

    id_set, id_count = zip(*sorted(zip(id_set, id_count), key=lambda v : v[1], reverse=False))

    print(id_set, id_count)

    top_three = id_set[:3]
    
    r = 1
    for t in top_three:
        r *= t

    return r



def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    print(f'Result: {result}')




if __name__ == "__main__":
    main()
