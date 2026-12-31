
class LockController:

    def __init__(self, on_unlock):
        self.on_unlock = on_unlock

    def unlock(self):
        """
        Called when the user taps the lock screen.
        Requests navigation to the main dashboard.
        """

        if self.on_unlock:
            self.on_unlock()
