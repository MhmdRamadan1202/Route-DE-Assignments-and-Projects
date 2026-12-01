"""file_utils.py - small reusable helpers for reading and writing text files."""


def read_lines(path):
    """Return the lines of a text file as a list of strings.

    Only the trailing newline characters are removed. Every other space
    (leading or trailing) stays unchanged, so strip() must NOT be used.
    """
    with open(path, "r") as file:
        return [line.rstrip("\r\n") for line in file]


def write_lines(path, lines):
    """Overwrite the file at *path* with the given strings, one string per line."""
    with open(path, "w") as file:        
        for line in lines:
            file.write(line + "\n")


def count_words(path):
    """Return the number of whitespace-separated words in a text file."""
    with open(path, "r") as file:
        return len(file.read().split())  
