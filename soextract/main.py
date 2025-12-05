from argparse import ArgumentParser
import logging
from pathlib import Path
from soextract.tool import extract_functions
from soextract.logger import logger

def cli():
    parser = ArgumentParser(description="JetBrains Internship Project .so File Function Extractor")
    
    # --input or -i 
    parser.add_argument(
        "-i", "--input",
        type=str,
        required=True,
        help="Path to the .so file"
    )
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose output"
    )

    args = parser.parse_args()

    logger.setLevel(logging.DEBUG if args.verbose else logging.INFO)

    with open(args.input, "rb") as f:
        data = f.read()

    funcs = extract_functions(data)

    logger.info(f"Extracted {len(funcs)} functions:\n- {'\n- '.join(funcs)}")

if __name__ == "__main__":
    cli()
