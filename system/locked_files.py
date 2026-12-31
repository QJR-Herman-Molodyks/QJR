
import os

def isLocked(filename):
    pass

def lock_file(filename, username, home):
    path = os.path.join(home, "..", "users", username, "sys", "locked_files.qjr")
    # print(path)

    if os.path.exists(filename):
        pass

lock_file("secret.txt", "user_1", "~/QJR/system")
