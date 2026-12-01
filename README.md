# Zero to Hero Python Coding

Learning to code from scratch using Python — structured from absolute basics to production-ready web APIs.

## How to use this repo
**Who it is for:** beginners with no coding experience, and C/C++ programmers who want to see how Python differs (look for the C++ comparisons in the memory, number and GIL lessons).

**Setup** (details in [01-python/environment.md](./01-python/environment.md)):
```sh
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

**Each section** has an `intro.md` (the concepts) and small runnable `.py` files. Read the intro, run each file, change something, and run it again:
```sh
python 05-lists/append.py
```

**Practice:** after sections 1-10, do the matching [exercises](./exercises/) and check them with `python -m pytest exercises/05-lists`.

**Suggested pace:** about one section per week alongside practice. Sections 1-10 are the core. Do not skip them for the web and database sections.

**Stuck?** Read the error from the bottom up and follow [01-python/debugging.md](./01-python/debugging.md).

**Lessons on how the machine works:** [memory](./01-python/memory.md), [how Python runs](./01-python/how_python_runs.md), [number storage](./02-numbers/representation.md), [text encoding](./04-strings/text_encoding.md), [Big-O](./08-dictionaries/big_o.md), [CPU cache](./19-numpy/cache.md), [the GIL](./16-concurrency/gil.md).

## Table of Contents

### Foundation
1. [Python](./01-python/) — environment setup, debugging, how Python runs code (bytecode), print, variables, memory model (names, references, mutability, garbage collection), comments, built-in functions, problem solving
2. [Numbers](./02-numbers/) — numeric types, math, casting, binary/octal/hex, two's complement, floating point
3. [Booleans](./03-booleans/) — True/False, bool(), isinstance(), comparisons
4. [Strings](./04-strings/) — manipulation, formatting, regex, Unicode and encodings
5. [Lists](./05-lists/) — ordered, mutable sequences
6. [Tuples](./06-tuples/) — immutable sequences
7. [Sets](./07-sets/) — unique collections

### Data Structures & Logic
8. [Dictionaries](./08-dictionaries/) — key-value pairs, Big-O and hash tables
9. [Expressions](./09-expressions/) — arithmetic, logical, bitwise operators
10. [Statements](./10-statements/) — if/elif/else, for, while, range
11. [Functions](./11-functions/) — args, lambdas, decorators, generators
12. [Exceptions](./12-exceptions/) — try/except, raise, finally, logging
13. [Testing](./13-testing/) — unittest, pytest, fixtures, mocking
14. [Imports](./14-imports/) — modules and packages

### Intermediate
15. [Files](./15-files/) — read/write, CSV, JSON, pickle, pathlib
16. [Concurrency](./16-concurrency/) — threading, multiprocessing, asyncio, the GIL and CPU cores
17. [OS & Config](./17-os/) — filesystem, directories, time, environment variables, .env files
18. [OOP](./18-oop/) — classes, inheritance, polymorphism, abstraction, type hints, dataclasses, enums
19. [NumPy](./19-numpy/) — arrays, math operations, CPU cache and memory layout
20. [Pandas](./20-pandas/) — dataframes, series, CSV
21. [Networks](./21-networks/) — sockets, client/server

### Data & Web
22. [Database](./22-database/) — SQLite
23. [Postgres](./23-postgres/) — PostgreSQL
24. [MongoDB](./24-mongodb/) — NoSQL
25. [Web](./25-web/) — web scraping with requests and BeautifulSoup
26. [Web Frameworks](./26-webframeworks/) — Flask and Django
27. [APIs](./27-api/) — REST concepts, FastAPI, API examples
28. [Capstone](./28-capstone/) — full CRUD REST API: FastAPI + OOP + testing + logging + config
