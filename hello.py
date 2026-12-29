import platform
import sys

def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print("مرحبًا من GitHub Actions")
    print(f"النظام: {platform.system()} {platform.release()}")
    print(f"المعالج: {platform.machine()}")
    print(f"Python: {sys.version.split()[0]}")

if __name__ == "__main__":
    main()
