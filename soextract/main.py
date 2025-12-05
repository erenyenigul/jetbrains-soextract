from argparse import ArgumentParser
from pathlib import Path
from soextract.tool import run_tool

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

    run_tool(Path(args.input), args.verbose)

if __name__ == "__main__":
    cli()
