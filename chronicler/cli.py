"""CLI - chronicler-core start/status/stop/doctor - v0.3.1
Ja vem conectado por dentro, zero-config, baterias incluidas.
"""
import argparse
import sys
from .core import ChroniclerCore

def main(argv=None):
    p = argparse.ArgumentParser(prog="chronicler-core")
    p.add_argument("cmd", choices=["start","status","stop","doctor","mcp"], help="comando")
    p.add_argument("--home", default=None)
    args = p.parse_args(argv)
    core = ChroniclerCore(home=args.home)
    if args.cmd == "start":
        print("Chronicler Core v0.3.1 subindo em localhost:8765")
        print(f"Home: {core.storage.home}")
        print(f"Fontes ja conectadas por dentro: {list(core.fontes.keys())}")
        print("Automacao Leva 1 ativa: sussurro + captura em partes + ligacao dos pontos")
        print("PT canonico, EN espelho. Zero-config. Use Ctrl+C para parar.")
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
        print("Chronicler Core stop: finalize o processo start com Ctrl+C. Nenhum dado apagado.")
    elif args.cmd == "mcp":
        from .mcp_server import list_tools
        print(f"Tools PT+EN: {list_tools()}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
