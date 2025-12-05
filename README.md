# JetBrains Internship Project .so File Function Extractor

This cli tool extracts native functions from a given .so file. 

## Usage 

```
soextract -i libmylib.so
```

Arguments:
- `-i`, `--input`: Path to the input .so file (required).
- `-v`, `--verbose`: Enable verbose output (optional).

## Tests

To run the tests, use the following command:

```pytest
```

The tests compare the output of `readelf` with the output of this tool to ensure accuracy. You must have `readelf` installed on your system for the tests to work.

## Other

To install dependencies, run:

```poetry install
```

