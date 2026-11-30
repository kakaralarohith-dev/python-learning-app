import os
import sys
import customtkinter as ctk

# Ensure trinexa root directory is in python path
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from db.database import init_database, get_connection
from services.auth_service import AuthService
from db.models import Learner
from ui.views.auth_view import AuthView
from ui.main_window import MainWindow
from ui.theme import BG_DARK

class TriNexaApp(ctk.CTk):
    """
    Root TriNexa Desktop Application Window.
    """
    def __init__(self):
        super().__init__()

        # Appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("TriNexa — Learn. Code. Grow. (Python Desktop Academy)")
        self.geometry("1280x820")
        self.minsize(1024, 680)
        self.configure(fg_color=BG_DARK)

        # Initialize SQLite database
        init_database()
        self._ensure_demo_user()

        self.active_learner: Learner = None
        self.auth_frame = None
        self.main_window = None

        self.show_auth_screen()

    def _ensure_demo_user(self):
        """Ensures a verified default learner exists for immediate evaluation."""
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id FROM learners WHERE email = 'dharma@trinexa.dev'")
            if not cursor.fetchone():
                success, _, learner = AuthService.register(
                    email="dharma@trinexa.dev",
                    password="python2026",
                    full_name="Dharma Learner"
                )
                if learner:
                    cursor.execute("UPDATE learners SET is_verified = 1 WHERE id = ?", (learner.id,))
                    conn.commit()
        finally:
            conn.close()

    def show_auth_screen(self):
        if self.main_window:
            self.main_window.destroy()
            self.main_window = None

        self.auth_frame = AuthView(self, on_login_success=self.on_login_success)
        self.auth_frame.pack(fill="both", expand=True)

    def on_login_success(self, learner: Learner):
        self.active_learner = learner
        if self.auth_frame:
            self.auth_frame.destroy()
            self.auth_frame = None

        self.main_window = MainWindow(self, learner=learner, on_logout=self.show_auth_screen)
        self.main_window.pack(fill="both", expand=True)

def main():
    app = TriNexaApp()
    app.mainloop()

if __name__ == "__main__":
    main()
