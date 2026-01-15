import sys
from src.generator import PortfolioGenerator

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <content_dir> [output_dir]")
        sys.exit(1)

    content_dir = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "output"

    generator = PortfolioGenerator(content_dir, output_dir)
    generator.generate()

if __name__ == "__main__":
    main()
