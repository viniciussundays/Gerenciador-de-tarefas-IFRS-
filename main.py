import argparse
from src.menu import main

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerenciador de tarefas IFRS")
    parser.add_argument("--arquivo", help="Caminho alternativo para o JSON")
    args = parser.parse_args()
    main(args.arquivo)
