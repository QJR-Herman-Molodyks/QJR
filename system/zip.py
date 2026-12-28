# A Zip-Archive controlling module for Q-J-R System

from zipfile import ZipFile
from file_work import check_permission
from argUtils import detect_all_args
from os import chdir, mkdir


# Archive a File
def zip_file(args, user_db, username):
    if not check_permission(user_db, username):
        print("\033[31mPermission denied. Guests can't create zip files.\033[0m")
    else:
        zip_filename = detect_all_args(args)[0]
        files = detect_all_args(args)[1:]
        try:
            with ZipFile(zip_filename, 'w') as zipf:
                for elem in files:
                    print(f"[QJRzip] Zipping file -> {elem}")
                    zipf.write(elem)
                # zipf.write(file_to_zip)
            print(f"Zipped files into '{zip_filename}' successfully.")

        except Exception as e:
            print(f"\033[31mError zipping file: {e}\033[0m")

# Unarchive a file
def unzip_file(zip_filename, user_db, username):
    if not check_permission(user_db, username):
        print("\033[31mPermission denied. Guests can't unzip files.\033[0m")
    else:
        try:
            with ZipFile(zip_filename, 'r') as zipf:
                target = zip_filename.replace(".zip", "")
                mkdir(target)
                chdir(target)

                zipf.extractall()
                chdir("..")
            print(f"Unzipped '{zip_filename}' successfully.")
        except FileNotFoundError:
            print("\033[31mZip file not found.\033[0m")
        except Exception as e:
            print(f"\033[31mError unzipping file: {e}\033[0m")


# View a list of files in an Archive
def zip_read(zip_filename):
    try:
        with ZipFile(zip_filename, 'r') as zipf:
            file_list = zipf.namelist()
        print(f" === Files in '{zip_filename}' === ")
        count = 0
        for file in file_list:
            count += 1
            # print(f"\033[1m {count:>5} |\033[0m {file}")
            print(f" {count:>5} | {file}")
        print(f"\nTotal files -> {count}")
    except FileNotFoundError:
        print("\033[31mZip file not found.\033[0m")
    except Exception as e:
        print(f"\033[31mError listing zip file: {e}\033[0m")

# Add files to an existing archive
def zip_add(zip_filename: str, files: list, user_db: dict, username: str):
    if not check_permission(user_db, username):
        print("\033[31mPermission denied. Guests can't add files to Zip-Archives.\033[0m")
    else:
        try:
            with ZipFile(zip_filename, 'a') as zipf:
                print(f" === Adding files to '{zip_filename}' === ")
                for elem in files:
                    print(f"[QJRzip] Adding file -> {elem}")
                    zipf.write(elem)
                print(f"\033[32mAdded files into '{zip_filename}' successfully.\033[0m")
        except FileNotFoundError:
            print("\033[31mZip-file not found.\033[0m")