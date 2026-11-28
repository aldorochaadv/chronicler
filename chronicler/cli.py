"""CLI - v0.5.0"""
import argparse, sys
from .core import ChroniclerCore
def main(argv=None):
    p = argparse.ArgumentParser(prog="chronicler-core")
    p.add_argument("cmd", choices=["start","status","stop","doctor","mcp"])
    p.add_argument("--home", default=None)
    args = p.parse_args(argv)
    core = ChroniclerCore(home=args.home)
    if args.cmd == "start":
        print("Chronicler Core v0.5.0 subindo em localhost:8765")
        print(f"Home: {core.storage.home}")
        print(f"Fontes ja conectadas: {list(core.fontes.keys())}")
        print("v0.5.0: chips + conversa inteira + retorno ao tema + escuta seletiva + pergunta como gatilho")
        try:
            import time
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("Chronicler Core parado.")
    elif args.cmd == "status":
        print(core.status())
    elif args.cmd == "doctor":
        print(core.doctor())
    elif args.cmd == "stop":
        print("Chronicler Core stop: Ctrl+C. Nenhum dado apagado.")
    elif args.cmd == "mcp":
        from .mcp_server import list_tools
        print(f"Tools PT+EN: {list_tools()}")
    return 0
if __name__ == "__main__":
    sys.exit(main())