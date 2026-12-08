"""AI GYM TRAINER entry point. Run with:  python main.py"""
import logging
from config import LOG_PATH
from core.database import get_connection, init_db
from core.logging_setup import setup_logging, show_error
from core.migrations import run_migrations
from core.repository import Repository

log = logging.getLogger("gym.main")
_APP = [None]      # the running app window, so error dialogs can attach to it


def _on_tk_error(exc_type, exc, tb) -> None:
    """Errors inside button clicks etc. are logged and shown, instead of silently vanishing."""
    log.error("Error in UI callback", exc_info=(exc_type, exc, tb))
    try:
        from ui import dialogs
        dialogs.show_error(_APP[0], "Something went wrong",
                           f"The app hit an unexpected error. Your saved data is safe.\nDetails are in:\n{LOG_PATH}")
    except Exception:
        pass


def main() -> None:
    setup_logging()
    log.info("AI GYM TRAINER starting")

    try:
        conn = get_connection()
        init_db(conn)
        run_migrations(conn)                 # upgrades older databases without losing data
        repo = Repository(conn)
        repo.seed_exercises()
    except Exception:
        log.exception("Startup failed while opening the database")
        show_error("AI GYM TRAINER", f"The database could not be opened.\nDetails are in:\n{LOG_PATH}")
        raise SystemExit(1)

    try:
        from ui.app import GymTrainerApp
    except ModuleNotFoundError as exc:
        log.error("Missing dependency: %s", exc.name)
        raise SystemExit(f"Missing dependency: {exc.name}. Run:  pip install -r requirements.txt")

    try:
        app = GymTrainerApp(repo)
        _APP[0] = app
        app.report_callback_exception = _on_tk_error
        app.mainloop()
    except Exception:
        log.exception("The app crashed")
        show_error("AI GYM TRAINER", f"The app closed unexpectedly.\nDetails are in:\n{LOG_PATH}")
        raise SystemExit(1)
    finally:
        conn.close()
        log.info("AI GYM TRAINER closed")


if __name__ == "__main__":
    main()
