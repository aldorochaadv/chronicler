"""CLI - v0.6.0 Bridge"""
import argparse, sys
from .core import ChroniclerCore
def main(argv=None):
    p = argparse.ArgumentParser(prog="chronicler-core")
    p.add_argument("cmd", choices=["start","status","stop","doctor","mcp","api"])
    p.add_argument("--home", default=None)
    args = p.parse_args(argv)
    core = ChroniclerCore(home=args.home)
    if args.cmd == "start" or args.cmd == "api":
        from .api import run
        run()
    elif args.cmd == "status":
        print(core.status())
    elif args.cmd == "doctor":
        print(core.doctor())
    elif args.cmd == "stop":
        print("Chronicler Core stop: Ctrl+C. Nenhum dado apagado.")
    elif args.cmd == "mcp":
        from .mcp_server import main as mcp_main
        mcp_main()
    return 0
if __name__ == "__main__":
    sys.exit(main())