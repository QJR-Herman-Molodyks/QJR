# Q-J-R
Official Q-J-R Free Software repository

## Q-J-R System Integrated Operating Shell (IOSH) is fully Free and Open-Source Cross-Platform Software that gives you the same workflow and productive Console (Command Line) functionality on different OSes. It includes custom File-Work Utilities, Compilers, Linkers, UNIX Toolchain Tools, User Hierarchy, File System, Execution Formats, Full Q-J-R Intergration, Security Features and OS integration. It works with "zero-dependencies" technology: "Run & Use".

![qjrsys_image](qjr-new-6-10-0.png)

### Future Plans and Ideas:

- 🔋 Add battery percentage info (for laptops/computers/portable computers with connected battery) ✅ done
- 📝 NEW NOTES: Stickies app!
- 💡 Control everything better and get higher productivity with a dashboard app! ✅ done
- 🛠️ New tab 'apps' with new apps and utilities! ✅ done
- 🕹️ Use a console history with arrow keys!
- 📄 Open / edit files with the selected encoding (using: read <filename> <encoding>, if <encoding> is None: <ecncoding> = UTF-8) ✅ done
- 🧮 Add feature to count characters, words, line in files ✅ done
- ↔️ Add file merge feature ✅ done
- 🖊️ Update text editor to the more advanced one ✅ done
- 🗒️ Add advanced log control ✅ done
- ✔️ Add 'log list' command to get log list from {home}/db/logs (only logs) (we've made even MORE ADVANCED this command, btw) ✅ done
- 🔧 Add QJRdebug: get_time(), rec_log(), debug_msg(), runtime_note(), debug_warning(), debug_log(), get_data() ✅ done
- ⚙️ Integrate QJRsphere ✅ done
- 🔩 Update QJRas, QJRcc, QJRld and QJRmake
- 📟 Add real Binary working features (.qjrbin, .bin, etc.)
- 🔄 Update .qjrexc, .qjrelf
- 📋 Add new command list look ('help' command)
- 🔧 Add features for a conhost configuration.
- 🐧 Add Linux subsystem for Q-J-R
- ⬇️ Integrate QJRligvo
- ⚙️ Add own user configuration system
- 🔐 Add file locking feature

#### Future Releases Plan:

**7.0.0**  - January, 2027   
**7.1.0**  - January, 2027   
**7.2.0**  - February, 2027   
**7.3.0**  - March, 2027   
**7.4.0**  - April, 2027   
**7.5.0**  - May, 2027   
**7.6.0**  - June, 2027   

----------------------------------------------------------------------------
| Latest | Stable | Last supported | Modified and remastered |
|--------|--------|----------------|-------------------------|
| 6.12.0 | 6.12.0 |     1.0.0      |         1.5.2           |  


To run QJR System you need Python 3.7 or higher.
#### Supported on:

1. macOS (OS X 10.4 or higher)
2. Linux (from source code)
3. UNIX  (from source code)
4. iOS   (iOS 11 or higher)
5. Android (Android 9 or higher)
6. iPadOS (iPadOS 13 or higher) (Lower iPadOS didn't exist, the first iPadOS is 13)
7. Darwin (15.0.0 or higher)
8. OpenBSD (from source code)
9. FreeBSD (from source code)
10. PowerIBM (from source code)
11. NinjaX_OS (v1.0 or higher)
12. Sun Solaris (from source code)
13. NetBSD (from source code)
14. AIX (from source code)
15. Windows (died, last release: 5.11.2 (2025-11))

#### Release notes:

## 6.12.0 (2026-12-31)

- 🔧 **Help View Bugfix** - Fixed bugs with help view
- 🛠️ **Help View Logic Optimization** - Optimized help view logic
- 🔄 **Updates for Help View Settings** - Updated Help view setting (fixed problems for proper work)

## 6.11.1 (2026-12-28)

- 🔧 **Logon** - Fixed bugs with user logging on and DB hash, HMAC checking

## 6.11.0 (2026-11-01)

- ↙️ **Replace** - Added feature to replace some text in file to another (usage: replace "<filename>" "<text>" "<change_to>")
- 🗜️ **Multiple files in a Zip** - Added feature to compress multiple files to 1 Zip-Archive (usage: zip "<archive_name>.zip" "<file_1>" "<file_2>" "<and_another_files_that_you_need>"
- 📚 **Read Zip-Archives** - Added feature to read Zip-Archive content without extracting (usage: readzip <archive_name>.zip)
- 📟 **Binaries** - Now you can easily work with a binary files: read ("readbin <filename>"), write ("writebin "<filename>" <your_binary>" or "writebin "<filename>"")
- 🔗 **Add files to Zip-Archives** - Added feature to add files into an existing Zip-Archive without recompressing (usage: zipadd "<archive_name>.zip" "<filename_1>" "<filename_2>"

## 6.10.3 (2026-10-19)

- 🖥️ Updated QJRas and QJRcc to v1.0.1: (QJRbinutils v1.0.1)
- 🛠️ Minor changes

## 6.10.2 (2026-10-06)

- 📊 Added new component: QJRdashboard (running: dashboard)
- 📊 Updated System Monitor to show Memory usage as a graphic line
- 🔨 Changed default component version variables to constants
- 🛠️ FIX: Fixed problems with an empty commands in history

## 6.10.1 (2026-10-03)

- 📰 Added 'history' command to view your previous commands list

## 6.10.0 (2026-10-01)

- ⚙️ Added QJRsphere Integration (More: QJRsphere help)
- 🖥️ Added QJRsphere Console
- 🔧 Added QJRdebug System
- 📝 Updated a notepad version: v2.0 -> v2.2
- 🛡️ Added Security from modifying QJRsphere DBs
- 🔨 Fixed problems with a status emojis in a Logging System
- 🔄 Updated QJRlog: Added new argument: list (to view the log list in a directory), usage -> 'log list <path>' or 'log list', also changed from 'log open <log>' to 'log read <log>'
- 📁 Minor file system updates
- 🛠️ Other minor changes

## 6.9.3 (2026-09-20)

- 📊 Updated QJRsystemMonitor: Fixed CPU percentage Exceptions and Behavior
- 🔨 Updated ConHost: Changed System Monitor command: "system monitor" -> "sysmon"
- 🔴 Enabled Error Text Messages Back On

## 6.9.2 (2026-09-19)

- 🛠️ Fixed errors with different OS Path styles
- 📁 Tiny FS edits (system/db/version)

## 6.9.1 (2026-09-15)

- ⏱️ Q-J-R System Now Has An Uptime
- 🛠️ Fixed bugs with Home DB Loading (Especially: **KeyError**)
- 🔄 Updated a neofetch

## 6.9.0 (2026-09-13)

- ↔️ Added possibility to merge files ("merge "<filename_1>" "<filename_2>"" => then: enter the target of marked filename)
- 🧮 Added possibility to count characters, lines, words in a file
- 🔌 Added possibility to manage your hostname (details: hostname help)
- ↪️ Added QJRbackup (details: qjrbackup help)
- 🛠️ Fixed bugs with users and other components, applied minor changes

## 6.8.0 (2026-09-04)

- 🚀 Updated 2-argument command syntax: new: <command> "<arg_1>" "<arg_2>"
- 🔨 Fixed 15 bugs
- 🛠️ Minor changes
- ❕ Changed error messages
- 🧮 Updated portable string calculator (v1.1): now it supports negative numbers!
- ℹ️ Updated file information tool

## 6.7.0 (2026-08-23) (This update is STRONGLY recommended for Q-J-R System Users if they're using an older version of Q-J-R System)

- 🔨 INTRODUCING: QJRas, QJRcc, QJRld, QJRmake - Q-J-R Compilers
- ▶️ New executable types: QJRexc, QJRelf, QJRo, QJRrun
- ➡️ New component: QJRrun - to run Q-J-R Executable Files
- ⚙️ Made 'sudo' subsystem
- 🛠️ Fixed 40+ bugs:
  Here's the most important bugs that were fixed:    
  1. 🟰 Eval can run any Python code
  2. 🐍 Full Python access is allowed for any users
  3. 📁 Path Errors
  4. 🏠 Home DB errors when you create new user
  5. ❔ Bugs with Displaying of Help
  6. 📋 String Format Error
  7. ❗️ Exception Detection Error
  8. 🔄 Circular Imports
  9. 🏷️ File Type Recognition Initializes File Tagging System Every Time It Detects File
  10. ✂️ Tags don't remove after file/directory deletion

- 🛡️ Security Updates
- 🟢 System Optimization
- 🔐 Guests now can't: create, delete, rename, copy, merge, move, etc. with files/directories
- 🗂️ Added more file types for recognizing
- 🌳 Now you can run a File Tree with "tree"
- 🧮 Added new calculator function: "calc <expression>" instead of eval
- 🔧 Other system improvements and minor changes
 

## 6.6.4 (2026-07-05)

- 🏡 Added homes for users
- 👑 Added 'sudo' command to get admin access for session

## 6.6.3 (2026-06-24)

- 🖊️ Log critical problem fixed!
- 👤 Fixed problems with users and added permissions

## 6.6.2 (2026-06-22)

- 🛡️ QJRsecurity 2.2: user password SHA512 dual-hash, unique HMAC signature for authendification file and more
- 🔨 Bugfix

## 6.6.1 (2026-06-20) 

- ☑️ Made prettier information view at system start
- 📄 Added advanced logging system: writing, openinig, cleaning logs
- 🔨 Minor changes 

## 6.6.0 (2025-06-15)

- 🛡️ Added QJRsecurity 2.0: hashed password, brootforce security, lockdown, delete authendefication gate file security, other securoty features.
- 👤 Added better multiuser support (almost advanced): useradd, deliuser, userlist, passwd. Users: add, delete, list. Also changing password available (admins can change users passwords: passwd <user>)
- 🔨 Global Optimization
- 📜 Added QJRtemp support
- 🛠️ Bugfix: delete folder bugs and other
- 📦 QJRpkg package manager added
- 🔗 Other changes

## 6.5.2 (2026-05-27)

- 🖥️ Updated neofetch. Added CPU and GPU recogniaition by architecture. Added architecture output and a color map.
- 🖊️ Made small edits and optimization

## 6.5.1 (2026-05-25)

- 📄 Added new file size view that is easier and better for user

## 6.5.0 (2026-05-23)

- 🔨 Math-commands execution Optimization
- 💻 'psutil' library is now built-in into a Q-J-R System
- 🟢 Neofetch Q-J-R ASCII logo changed, so now Python doesn't say WARNING about that.
- ⚒️ Other features
- 🔊 Updated echo. Added '$' option, such as: $PATH; $VER; $PYTHON
- 🔎 Added possibility to search files and lines by a content: usage: find <content>
- 🔢 Added line numberation in files: read command.
- 🛠️ Made global optimization

## 6.4.0 (2026-04-31)

- 🔨 Optimization
- ⏰ New 'clock' app
- 🗄️ UNIX filesystem under system support (not for user)
- 🪏 QJRassembly interpreter is now built-in the Q-J-R System!
- ⚒️ Other features

## 6.3.5 (2026-03-22)

- 🗜️ Made a GLOBAL code optimization
- 🌉 Added a beatiful ASCII art on a start

## 6.3.4 (2026-03-22)

- 🔍 Added search command for easy file search by name! Usage: search <filenames>; Example > search file.txt
- 🪏 Added 'index' command. Usage: index <word> <index>: index text 1
- 🔨 Fixed bug with 'clear' command

## 6.3.3 (2026-03-08)

- ℹ️ Added a UNIX neofetch command

## 6.3.2 (2026-03-06)

- 🔨 Added new features and apps such as a factorial

## 6.3.1 (2026-03-05)

- 🛠️ HUGE CODE OPTIMIZATION

## 6.3.0 (2026-03-01)

- 🔢 Added math tab and features, such as: abs, round, sin, cos, tan, exp, sqrt
- 🛠️ Optimization
- 🔨 Added developer tab with developer commands
- 📦 New 2D models: teapot!!!
- 🪚 New 2D models: cup_1, cup_2!!!


## 6.2.9

## 6.2.8

## 6.2.7 (2026-02-08)

- 📂 Fixed bug with venv
- 🔧 Fixed pug with Network connector app

## 6.2.6 (2026-02-08)

- 🛜 Added possibility to connect to the network

## 6.2.5 (2026-02-05)

- 🔧 Added new file types support

## 6.2.4 (2026-02-04)

- ✨ NEW FEATURE: DDoS Attack simulation (run with 'ddos')

## 6.2.3 (2026-02-03)

- 🛠️ Bugfix
- 🧱 Code optimization
- 🔧 Minor changes

## 6.2.2 (2026-02-01)

- 🔧 Code optimization
- ✨ Added new features
- 🛠️ Bugfix

## 6.2.1 (2026-02-01)
 
 - Added feature of moving files
 - Added Library feature
 - Minor changes
 - Bugfix

## 6.2.0 (2026-02-01)

 - Added 'UNIX COMMANDS' section to the command list
 - Improved detailed file list with file types and icons
 - Added '~' path to get back home system folder: ls, cd
 - Bugfix
 - Fixed a critical bug
 - Little code optimization
 - Added a security message if you're running not from the correct folder.
 - Come code improvements
 - Fixed bugs with file listing
 - Added new possibility to copy files

## 6.1.4

 - Code optimization

## 6.1.3

 - Added new command / utility : 'howmanydays'
 - Improved files list data
 - Improved 3D models

## 6.1.2

 - Bugfix

## 6.1.1 (2025-01-10):

 - Updated logon screen
 - Updated calculator to v1.4.2

## 6.1.0 (2025-01-09):

- Added new 3D models: cube-2, cube-2 transprent
- Bugfix
- Code optimization
- Added new command: 'log'
- Added new command: 'uname'

## 6.0.2 (2025-01-03):

- Bugfix
- Optimization
- Made QJR System more flexible

## 6.0.1 (2025-01-01):
- Added a trasparent cude, triangle and pyramid 3D models
- Also 2D square model
- Advanced time clock app

## Q-J-R SERVER 1.6 (2025-01-01)

- Updated Server kernel to 6.0.0
- Updated new user system

## 6.0.0 (2025-01-01)

- Added a 3D model support: cube
- Optimized code
- Bugfix

## 5.13.0 (2025-12-21):

- Added new features
- Optimized code
- Bugfix

## 5.12.14 (2025-12-14)

- Added support for 'dir' command
- Code optimization
- Bugfix

## 5.12.13 (2025-12-14)

- Fixed bug with 'guess_the_number'
- Updated 'guess_the_number' to v1.5!
- Code optimization

## 5.12.12 (2025-12-13)

- Helped users with requerement of module 'psutil': now in /system/ folder appears venv/ folder with the newest 'psutil' module

## 5.12.11 (2025-12-13)

- Fixed a critical bug with 'debug'

## 5.12.10 (2025-12-13)

- Fixed bug with 'hostname' command
- Optimized code

## 5.12.9 (2025-12-13)

- Bugfix

## 5.12.8 (2025-12-12)

- Updated and upgraded the new notepad (Now file can be edited with multiple strings)
- Optimized code
- Bugfix

## 5.12.7 (2025-12-11)

- Fixed bug with file properties error
- Have made Q-J-R System more alive
- Optimized code

## 5.12.6 (2025-12-10)

- Fixed bug with list setting
- Code optimization

## 5.12.5 (2025-12-09)

- Added 'clear' command, that allows to clear file content
- Code optimization

## 5.12.4 (2025-12-08)

- Updated 'Bin (Bit)' app to version 1.5.2
- Bugfix
- Code optimization

## 5.12.3 (2025-12-07)

- Updated 'Bin (Bit)' app to version 1.5.2

## 5.12.2 (2025-12-06)

- Added app 'Bit (Bit)' release 1.4.3 (without beta)
- Bugfix
- Code optimization

## 5.12.1 (2025-12-05)

- Added 'settings' app
- Added possibility to customize list files view from customizer utility
- Bugfix
- Code optimization

## 5.12.0 (2025-12-01) - GLOBAL

- Added color text conhost
- Added new customization for 'help' menu settings
- Added possibility to customize files list (only from ls.cfg)
- You can change directory now as 'cd <dir>'
- You can get a current path
- You can comment something with '#'
- You can get a debug information with 'debug'
- You can interact with external system console with 'console'
- You can write in files
- You can send message to echo with 'echo <message>'
- You can get your ip with 'ip'
- You can get your hostname with 'hostname'
- You can curl the web with 'curl <link>'
- You can interact with Git
- You can interact with Python
- You can get an information about current Q-J-R System release and other with 'info'
- You can zip files with 'zip'
- You can unzip files with 'unzip'
- You can code files with 'base64 <file>'
- Game 'Guess the Number!!!' is now in QJR! To play enter 'guess_the_number'
- You can rename files with 'rename <file>'
- You can get information about your network status with 'net-info'
- You cycle something with 'cycle'
- The randomizer right now are in Q-J-R System!
- You can get info about your processor architecture with 'arch'
- You can execute Python commands with 'exec <command>'
- You can make directories with 'mkdir <dir name>'
- Bugfix
- Code optimization
