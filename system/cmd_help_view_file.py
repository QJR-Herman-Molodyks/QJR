import os

def cmd_help_view_file(home):
    cmd_view_1 = [" - 🟢 CATEGORY - 1-st VIEW",
                  ["command_1", "command_2"]]

    cmd_view_2 = [[" - 🔴 CATEGORY - 2-nd VIEW",
                   "command_1", "command_2"]]

    with open(f"{home}/db/help.cfg", "r") as helpFile:
        helpFileOp = helpFile.read()
        if helpFileOp == "True":
            help_mode = 1
        else:
            help_mode = 2

    print(f"Mode -> {help_mode}")

    print(f"Your current view is -> {help_mode} ({'True' if help_mode == 1 else 'False'})")
    if help_mode == 1:
        print("Your current view example: ")
        print(cmd_view_1)

    elif help_mode == 2:
        print("Your current view is -> 2 (False)")
        print("Your current view example: ")
        print(cmd_view_2)

    select_new_view = input("Enter a new view (True/False/exit-for exit)> ")
    if select_new_view == "True":
        helpFileOp = "True"

    elif select_new_view == "exit":
        return

    else:
        helpFileOp = "False"

    with open(os.path.join(home, 'db', 'help.cfg'), "w") as fileHelp:
        fileHelp.write(helpFileOp)

    print("⚠️ NOTE: After entering you MUST restart the System to apply changes!!!")