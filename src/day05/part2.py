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
        exit(1)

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
    instructions = parse_instructions_from_data(input_data[0])
    number_set = process_instructions(instructions)
    return sum(number_set)

def parse_instructions_from_data(data:str):
    return re.findall(r"\[(?P<inst>[\d\w\*\-\>\+\/]+)\]\s*", data)

def process_instructions(instruction_list: list):
    memo = dict()
    frontier = deque()
    
    for instruction in instruction_list:
        frontier.appendleft((instruction, "0"))

    while len(frontier) > 0:
        memo_key = frontier.pop()
        if memo_key in memo:
            continue
        instruction, buffer = memo_key
        new_buffer = process_instruction(instruction, buffer)
        if len(new_buffer) > 4:
            new_buffer = buffer
        buffer_n = int(new_buffer)
        memo[memo_key] = buffer_n

        #print(f'Buffer: {buffer}, Instruction: {instruction}, Output: {new_buffer}')

        for instruction in instruction_list:
            frontier.appendleft((instruction, new_buffer))
    
    return set(memo.values())

def process_instruction(instruction: str, buffer: str):
    
    if "*" in instruction:
        return do_multiply(buffer, instruction.replace("*", ""))
    elif "/" in instruction:
        return do_divide(buffer, instruction.replace("/", ""))
    elif "->" in instruction:
        return do_replace(buffer, instruction.split("->"))
    elif "oct" in instruction:
        return do_oct(buffer)
    elif "bksp" in instruction:
        return do_bksp(buffer)
    else:
        return do_append(buffer, instruction)

def do_multiply(buffer: str, operand: str):
    return str(int(buffer) * int(operand))

def do_divide(buffer: str, operand: str):
    return str(int(buffer) // int(operand))

def do_replace(buffer: str, operands: list):
    b = list(buffer)
    for i,c in enumerate(b):
        if c == operands[0]:
            b[i] = operands[1]
    return ''.join(b)

def do_oct(buffer: str):
    return str(oct(int(buffer))[2:])

def do_bksp(buffer: str):
    r = "0"
    if len(buffer) > 1:
        r = ''.join(list(buffer)[:-1])
    return r

def do_append(buffer: str, operand: str):
    return str(int(buffer + operand))


def main():

    args = get_args()

    input_data = read_input(args)

    result = process(input_data)

    if result:
        print(f'Result: {result}')




if __name__ == "__main__":
    main()
