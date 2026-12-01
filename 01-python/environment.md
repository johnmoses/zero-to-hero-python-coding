# Setting Up Your Environment
Do this once before the rest of the course. Every later section assumes it.

## Why virtual environments
`pip install` puts packages somewhere on your machine. If every project shares that place, project A needing `django 4` and project B needing `django 5` will conflict. A **virtual environment** (venv) is a private folder holding its own Python and its own packages for one project. Delete the folder and nothing else is affected.

(C++ comparison: it is like keeping each project's libraries in its own `vendor/` folder instead of installing everything into `/usr/lib`.)

## Step 1: check Python
```sh
python3 --version      # this repo uses the version in .python-version
which python3          # where it lives
```
On Windows use `py --version`. To manage several Python versions, use `pyenv` (Mac/Linux) or the `py` launcher (Windows).

## Step 2: create and activate a venv
Run from the repo root. `venv` ships with Python, so there is nothing to install.
```sh
python3 -m venv .venv
```
Activate it:
```sh
source .venv/bin/activate        # Mac / Linux
.venv\Scripts\activate           # Windows (cmd / PowerShell)
```
Your prompt now starts with `(.venv)`. Leave it any time with:
```sh
deactivate
```
`.venv` is already listed in `.gitignore`. Never commit it.

## Step 3: install packages
```sh
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```
Using `python -m pip` guarantees pip belongs to the Python you are running.

Everyday commands:
```sh
python -m pip install requests        # add a package
python -m pip install requests==2.32.3  # exact version
python -m pip list                    # what is installed
python -m pip show requests           # details of one package
python -m pip uninstall requests
python -m pip freeze > requirements.txt   # record exact versions
```

## Step 4: verify
```sh
python env_info.py
```
`sys.prefix` should point inside `.venv`. If it does not, the venv is not active.

## Troubleshooting
| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError` after installing | Installed into a different Python | Activate the venv, use `python -m pip` |
| `command not found: python` | venv not active, or only `python3` exists | Activate, or use `python3` |
| `externally-managed-environment` error | Installing into the system Python | Create and activate a venv first |
| Editor shows import errors | Editor uses another interpreter | Select the `.venv` interpreter in the editor |
| Activation script blocked (Windows PowerShell) | Execution policy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

## Key takeaways
1. One venv per project.
2. Always activate before installing or running.
3. Use `python -m pip`.
4. Record dependencies in `requirements.txt` so others can reproduce your setup.
5. Never commit `.venv`.

## Exercises
1. Create a venv in a new empty folder, install `requests`, and run `env_info.py`. Then `deactivate` and run it again. What changed?
2. Install `requests`, run `pip freeze`, and notice it lists packages you never asked for. Why?
3. Delete the `.venv` folder and rebuild it from `requirements.txt`.
