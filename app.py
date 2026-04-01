from utils.files import ensure_directories, clear_temp_dir
from ui.console_view import print_banner
from pipeline.orchestrator import LiveDubOrchestrator


def main():
    clear_temp_dir()
    ensure_directories()
    print_banner()

    orchestrator = LiveDubOrchestrator()
    orchestrator.run()


if __name__ == "__main__":
    main()