import sys
import os
import subprocess

def parse_args(command):
    args = []
    current = ""
    in_quotes = False
    for char in command:
        if char == "'":
            in_quotes = not in_quotes
        elif char == " " and not in_quotes:
            if current:
                args.append(current)
                current = ""
        else:
            current += char
    if current:
        args.append(current)
    return args

def main():
    builtins = ["echo", "exit", "type", "pwd","cd"]
    while True:

        sys.stdout.write("$ ")
        command = input()

        if command.startswith("echo"):
            arg=command[5:]
            print(" ".join(parse_args(arg)))
            

        elif command.startswith("type"):
            arg = command[5:]
            if arg in builtins:
                print(f"{arg} is a shell builtin")
            else:
                path = os.environ.get("PATH", "")
                directories = path.split(os.pathsep)
                found = False
                for dir in directories:
                    full_path = os.path.join(dir, arg)
                    if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                        print(f"{arg} is {full_path}")
                        found = True
                        break

                if not found:
                    print(f"{arg}: not found")
        elif command == "pwd":
            print(os.getcwd())
        elif command.startswith("cd"):
            arg = command[3:].strip()
            if os.path.isdir(arg):
                os.chdir(arg)
            elif arg.startswith("~"):
                os.chdir(os.getenv("HOME"))
            else:
                print(f"cd: {arg}: No such file or directory",file=sys.stderr)
    
        elif command == "exit":
            break
        else:
            parts = parse_args(command)
            arg = parts[0]
            path = os.environ.get("PATH", "")
            directories = path.split(os.pathsep)
            found = False
            for dir in directories:
                full_path = os.path.join(dir, arg)
                if os.path.isfile(full_path) and os.access(full_path, os.X_OK):
                    subprocess.run(parts)
                    found = True
                    break

            if not found:
                print(f"{arg}: not found")

    pass


if __name__ == "__main__":
    main()
