from  tkinter import *
from  tkinter import ttk
import calculator_logic as c

oper = ''
first = 0
second = 0
result = 0

def calc():
    if oper == '+':
        result = c.add(first, second)
    elif oper == '-':
        result = c.subtruct(first, second)
    elif oper == '*':
        result = c.multiply(first, second)
    elif oper == '/':
        result = c.divide(first, second)


