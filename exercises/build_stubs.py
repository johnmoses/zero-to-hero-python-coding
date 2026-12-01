"""
Maintainer tool. Not for learners.

Generates, for every section folder, from solutions/exNN_*.py:
  - exNN_*.py     starter file (signature + docstring + NotImplementedError)
  - exercises.md  problem list built from the docstrings

Run from the repo root:  python exercises/build_stubs.py
Warning: this overwrites the starter files, so do not run it over your own work.
"""
import ast
from pathlib import Path

ROOT = Path(__file__).parent


def build_stub(source):
    tree = ast.parse(source)
    lines = source.splitlines()
    edits = []   # (first line to cut, last line to cut), 1-based
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            doc_end = node.body[0].end_lineno
            edits.append((doc_end + 1, node.end_lineno))
    for start, end in reversed(edits):
        lines[start - 1:end] = ['    raise NotImplementedError  # replace this line with your code']
    return '\n'.join(lines) + '\n'


def build_markdown(folder, source):
    tree = ast.parse(source)
    title = ast.get_docstring(tree)
    module = folder.glob('test_*.py').__next__().name.replace('test_', '')
    out = [f'# Exercises: {title}', '',
           f'Edit **`{module}`**. Each function has a description and examples. '
           'Replace `raise NotImplementedError` with your code, then check your work:', '',
           '```sh', f'python -m pytest exercises/{folder.name} -v', '```', '',
           'A failing test names the case that went wrong. Read it, fix one thing, '
           'run again. See [debugging](../../01-python/debugging.md) if you get stuck. '
           'A reference solution is in `solutions/`: try each exercise first.', '']
    for i, node in enumerate([n for n in tree.body if isinstance(n, ast.FunctionDef)], 1):
        args = ast.unparse(node.args)
        doc = ast.get_docstring(node)
        out += [f'## {i}. `{node.name}({args})`', '', '```text', doc, '```', '']
    return '\n'.join(out)


def main():
    for folder in sorted(ROOT.glob('[0-9][0-9]-*')):
        for solution in (folder / 'solutions').glob('ex*.py'):
            source = solution.read_text()
            (folder / solution.name).write_text(build_stub(source))
            (folder / 'exercises.md').write_text(build_markdown(folder, source))
            print('built', folder.name)


if __name__ == '__main__':
    main()
