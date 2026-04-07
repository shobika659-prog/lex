#!/usr/bin/env python3

# Main script to demonstrate all labs

from src.lexer import Lexer
from src.regex_to_nfa import regex_to_nfa
from src.nfa_to_dfa import nfa_to_dfa
from src.grammar_utils import remove_left_recursion, left_factor, compute_first, compute_follow
from src.parser import build_parsing_table
from src.shift_reduce import ShiftReduceParser
from src.leading_trailing import compute_leading_trailing
from src.lr0_items import compute_lr0_items
from src.intermediate_code import infix_to_postfix, infix_to_prefix, generate_quadruples, generate_triples
from src.code_generator import generate_code
from src.dag import build_dag
from src.data_flow import live_variable_analysis
from src.storage import StackAllocator

def main():
    print("=== Lexical Analyzer ===")
    code = "int x = 5 + 3;"
    lexer = Lexer(code)
    tokens = lexer.tokenize()
    for token in tokens:
        print(token)

    print("\n=== Regex to NFA ===")
    nfa = regex_to_nfa("a|b")
    print("NFA created")

    print("\n=== NFA to DFA ===")
    dfa = nfa_to_dfa(nfa)
    print("DFA created")

    print("\n=== Grammar Utils ===")
    grammar = {
        'S': [['S', '+', 'T'], ['T']],
        'T': [['T', '*', 'F'], ['F']],
        'F': [['(', 'S', ')'], ['id']]
    }
    no_lr = remove_left_recursion(grammar)
    factored = left_factor(no_lr)
    first = compute_first(factored, 'S')
    follow = compute_follow(factored, 'S', first)
    print("FIRST:", first)
    print("FOLLOW:", follow)

    print("\n=== Parsing Table ===")
    table = build_parsing_table(factored, 'S')
    print("Table built")

    print("\n=== Shift Reduce Parser ===")
    # Simplified
    print("Parser skeleton")

    print("\n=== Leading Trailing ===")
    leading, trailing = compute_leading_trailing(grammar)
    print("Leading:", leading)
    print("Trailing:", trailing)

    print("\n=== LR(0) Items ===")
    states, trans = compute_lr0_items(grammar, 'S')
    print("Items computed")

    print("\n=== Intermediate Code ===")
    expr = ['a', '+', 'b', '*', 'c']
    postfix = infix_to_postfix(expr)
    prefix = infix_to_prefix(expr)
    quads = generate_quadruples(postfix)
    triples = generate_triples(postfix)
    print("Postfix:", postfix)
    print("Prefix:", prefix)
    print("Quadruples:", quads)
    print("Triples:", triples)

    print("\n=== Code Generator ===")
    code = generate_code(quads)
    print("Code:", code)

    print("\n=== DAG ===")
    expr_tree = ('+', 'a', ('*', 'b', 'c'))
    dag = build_dag(expr_tree)
    print("DAG:", dag)

    print("\n=== Data Flow ===")
    cfg = [['x = 1', 'y = x + 2']]
    live_in, live_out = live_variable_analysis(cfg)
    print("Live analysis done")

    print("\n=== Storage Allocation ===")
    alloc = StackAllocator()
    addr = alloc.allocate(4)
    print("Allocated at:", addr)

if __name__ == "__main__":
    main()