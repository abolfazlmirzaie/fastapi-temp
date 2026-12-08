import subprocess
import sys

def run_command(command: list[str]) -> None:
    subprocess.run(command, check=True, shell=True)



def main() -> None:
    print("Creating Virtual Environment...")
    run_command(["uv", "venv"])

    print("Installing Dependencies...")
    run_command(["uv", "sync"])

if __name__ == "__main__":
    main()