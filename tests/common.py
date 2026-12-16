import os
import importlib


def get_example_input_path(year, day):
    return os.path.join('examples', f'y{year}', f'{day:02d}')


def get_day_result(year, day):
    modpath = f'adventofcode.y{year}.d{day:02d}'
    inpath = get_example_input_path(year, day)
    m = importlib.import_module(modpath)
    with open(inpath, 'r') as infile:
        result = m.run(infile, test=True)
    return result
