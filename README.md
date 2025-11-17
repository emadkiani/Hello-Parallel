# README

This project contains a simple Python program demonstrating parallel execution using the `multiprocessing` module. The script automatically detects the number of CPU cores and launches one worker process per core. Each worker prints a message identifying itself and its process ID.

## Requirements

- Python 3.8 or newer
- No external dependencies

## Running the program

Execute the script directly:

```
python hello_mp.py
```

On Windows, if multiple Python versions are installed:

```
py hello_mp.py
```

## Files

- **hello_mp.py** — main script demonstrating process-based parallel execution.

## Notes

The program uses multiple processes, not threads, to allow full CPU utilization on Python’s GIL-based runtimes.
