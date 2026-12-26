                               # Account models: who is logged in.

from abc import ABC, abstractmethod
import gui.user_gui as user_gui


# Parent class (abstract).
# ABC = "Abstract Base Class": you cannot make a plain Account(...),
# only a User(...) or an Admin(...)
# It holds what every account has in common
class Account(ABC):
    def __init__(self, uid, username, phone):
        self.uid = uid
        self.username = username
        self.phone = phone

    # Every child class MUST write its own open_screen
    # otherwise Python will not let you create that child.
    @abstractmethod
    def open_screen(self, login_screen):
        pass


# Child class: inherits uid, username, phone and __init__ from Account.
class User(Account):
    # Same method name as in Admin,but different job = polymorphism.
    # login_screen is the login_register_gui object from gui.py
    # so this method can reach its window and its data
    def open_screen(self, login_screen):
        userdetails = [self.uid, self.username, self.phone]
        user_gui.gui(login_screen.sim_window, userdetails)
        login_screen.User.pack_forget()
        login_screen.Password.pack_forget()
        login_screen.save_button.pack_forget()
        login_screen.exit_button.pack_forget()


# Admin class: also inherits everything from Account.
class Admin(Account):
    def open_screen(self, login_screen):
        # Admin screen is not made yet (admin_gui.py is empty)
        # so nothing happens
        pass
