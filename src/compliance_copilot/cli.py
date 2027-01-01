"""What every script does around its main()."""

from collections.abc import Callable

from compliance_copilot.config import SettingsError


def run(main: Callable[[], int]) -> int:
    """The exit code of main(); a wrong value in .env is shown as a message, not as a Python error."""
    try:
        return main()
    except SettingsError as error:
        print(f"[ERREUR] {error}")
        return 1
