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


def parse_instructions_from_data(data:str):
    return re.findall(r"\[(?P<inst>[\d\w\*\-\>\+\/]+)\]\s*", data)

def process(input_data: list):
    instructions = parse_instructions_from_data(input_data[0])
    
    #number_set = r_process(instructions, [], 3)
    number_set = r_process(instructions, [], len(instructions))

    #print(number_set)
    return sum(number_set)

def r_process(instruction_list: list, program: list, depth_dec: int):

    number_set = set()

    if depth_dec == 0:
        r = execute_program(program)
        number_set.add(r)

    else:
        for idx in range(len(instruction_list) + 1):
            if idx >= len(instruction_list):
                r = r_process(instruction_list, program, depth_dec - 1)
                number_set |= r
            else:
                instruction = instruction_list[idx]
                r = r_process(instruction_list, program + [instruction], depth_dec - 1)
                number_set |= r
    
    #print(number_set)

    return number_set





def execute_program(program:list):
    buffer = '0'

    for instruction in program:
        b = process_instruction(instruction, buffer)
        if len(b) <= 4:
            buffer = b
    return int(buffer)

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
