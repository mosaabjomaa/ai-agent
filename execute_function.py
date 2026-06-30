from functions.write_file import write_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file


def execute_function(name, args):
    args = dict(args)

    if name == "get_files_info":
        return get_files_info("calculator", **args)

    if name == "get_file_content":
        return get_file_content("calculator", **args)

    if name == "write_file":
        return write_file("calculator", **args)

    if name == "run_python_file":
        return run_python_file("calculator", **args)

    return f"Error: unknown function {name}"
