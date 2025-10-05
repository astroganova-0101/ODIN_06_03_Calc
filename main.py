from  tkinter import *
from  tkinter import ttk
import calculator_logic as c

oper = ''
first = 0
second = 0
result = 0

def calc():
    global second
    second = float(entry.get())
    if oper == '+':
        result = c.add(first, second)
    elif oper == '-':
        result = c.subtruct(first, second)
    elif oper == '*':
        result = c.multiply(first, second)
    elif oper == '/':
        result = c.divide(first, second)


def enter_number(number):
    entry.insert(END, number)

def clear_entry():
    entry.delete(0, END)

def set_operation(operation):
    global first, oper
    first = float(entry.get())
    oper = operation
    entry.delete(0. END)