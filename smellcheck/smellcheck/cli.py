#!/usr/bin/env python3

from colorama import init, Fore, Style
init()
YELLOW = Fore.YELLOW
RESET = Style.RESET_ALL

import os
import re
import ast
import argparse

# Suspicious meaningless names
MEANINGLESS_NAMES = {
    "foo", "bar", "baz", "temp", "data", "xyz", "abc",
    "asdf", "qwe", "test", "var", "value", "thing", "stuff"
}

# --- General Checks ---
def is_meaningless(name):
    return (
        name.lower() in MEANINGLESS_NAMES or
        len(name) <= 2 or
        re.match(r"^[a-z]{1,2}\d?$", name, re.IGNORECASE)
    )

def find_inconsistent_naming(names):
    casings = set()
    for name in names:
        if "_" in name:
            casings.add("snake")
        elif re.match(r"^[a-z]+(?:[A-Z][a-z]*)+$", name):
            casings.add("camel")
        elif re.match(r"^[A-Z][a-zA-Z]+$", name):
            casings.add("pascal")
    return len(casings) > 1

# --- Python Analyzer ---
def analyze_python_file(filepath, lines):
    smells = []
    all_names = set()
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            tree = ast.parse(f.read())
    except SyntaxError:
        return []

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            name = node.name
            lineno = node.lineno
            all_names.add(name)
            if is_meaningless(name):
                smells.append((lineno, 'Meaningless Name', name))

        elif isinstance(node, ast.Name):
            name = node.id
            lineno = getattr(node, 'lineno', None)
            all_names.add(name)
            if is_meaningless(name) and lineno:
                smells.append((lineno, 'Meaningless Variable', name))

    if find_inconsistent_naming(all_names):
        smells.append((0, 'Inconsistent Naming Style', ', '.join(sorted(all_names))))
    return smells

# --- Java Analyzer ---
def analyze_java_file(filepath, lines):
    smells = []
    all_names = set()
    pattern_variable = re.compile(r"\b(?:int|float|String|char|boolean|double|long)\s+([a-zA-Z_][a-zA-Z0-9_]*)")
    pattern_method = re.compile(r"(?:public|private|protected)?\s*(?:static)?\s*(?:[\w<>]+)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*\(")
    pattern_class = re.compile(r"\bclass\s+([A-Z][a-zA-Z0-9_]*)")

    for lineno, line in enumerate(lines, start=1):
        for match in pattern_variable.findall(line):
            all_names.add(match)
            if is_meaningless(match):
                smells.append((lineno, 'Meaningless Variable', match))
        for match in pattern_method.findall(line):
            all_names.add(match)
            if is_meaningless(match):
                smells.append((lineno, 'Meaningless Method', match))
        for match in pattern_class.findall(line):
            all_names.add(match)
            if is_meaningless(match):
                smells.append((lineno, 'Meaningless Class', match))

    if find_inconsistent_naming(all_names):
        smells.append((0, 'Inconsistent Naming Style', ', '.join(sorted(all_names))))
    return smells

# --- Language Dispatcher ---
def analyze_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()

    if filepath.endswith(".py"):
        return analyze_python_file(filepath, lines)
    elif filepath.endswith(".java"):
        return analyze_java_file(filepath, lines)
    else:
        return []

# --- Main Logic ---
def main(folder):
    if not os.path.isdir(folder):
        print(f"{YELLOW}[!] Folder not found: {folder}{RESET}")
        return

    print(f"\nScanning folder: {folder}")
    for filename in os.listdir(folder):
        if not (filename.endswith(".py") or filename.endswith(".java")):
            continue

        filepath = os.path.join(folder, filename)
        smells = analyze_file(filepath)

        if smells:
            print(f"\n{YELLOW}File: {filename}{RESET}")
            for lineno, smell_type, name in smells:
                line_info = f"Line {lineno}" if lineno > 0 else "Line N/A"
                print(f"  {line_info:<10} | {YELLOW}{smell_type:<25} --> {name}{RESET}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Code Smell Detector for Python and Java")
    parser.add_argument("folder", help="Path to folder containing source code files")
    args = parser.parse_args()
    main(args.folder)
