import re

test_list = [
    'Alice eats apples.',
    'Bob pets cats.',
    'Carol throws baseballs.',
    'Alice throws Apples.',
    'BOB EATS CATS.',
    'RoboCop eats apples.',
    'ALICE THROWS FOOTBALLS.',
    'Carol eats 7 cats.',
]

obj_regex = re.compile(r'^(Alice|Bob|Carol) (eats|pets|throws) (apples|cats|baseballs).$', re.I)

for name in test_list:
    find_regex = obj_regex.search(name)
    if(find_regex is not None):
        print(find_regex.group())
