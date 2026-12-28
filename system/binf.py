# Binary Reading & Writing module
# for Q-J-R System.

import os
import struct

from file_work import check_permission

def read_bin(filename):
    try:
        print(f" === {os.path.basename(filename)} === ")
        with open(filename, 'rb') as f:
                # print(f.read())
                # listfl = f.readlines()
                # count = 0
                # for elem in listfl:
                #     count += 1
                #     # print(f"[{count}] {elem.decode()}")
                #     hx = elem.to_bytes(4, byteorder='little')
                #     # print(f"[{count}] {elem}")
                #     print(f"[{count}] {hx}")
                #     # print(f"[{count:^5}]  {elem}")
                # print(f"Rows -> {len(listfl)}")
                data = f.read()
                count = 0

                for offset in range(0, len(data), 16):
                    count += 1

                    chunk = data[offset:offset + 16]
                    hx = " ".join(f"{byte:02X}" for byte in chunk)
                    print(f"[{count}] {hx}")

    except FileNotFoundError:
        print(f"No such file or directory -> {filename}")
    except Exception as e:
        print(f"An error occurred while reading {filename} -> {e}")

# def write_bin(filename, data, user_db, username):
#     if not check_permission(user_db, username):
#         print(f"\033[91mBinary file writing error -> Guests can't edit or modify files!\033[0m")
#     else:
#         if type(data) is bytes:
#             if os.path.exists(filename):
#                 askConfirmation = f"\033[91mThe following file is already exists! Do you want to overwrite it? (y/N) $ \033[0m"
#                 if askConfirmation.lower() == "y":
#                     pass
#                 else:
#                     return
#             else:
#                 try:
#                     with open(filename, 'wb') as f:
#                         f.write(data)
#
#                     print(f"Successfully wrote binary data to file -> {filename}")
#                 except PermissionError:
#                     print("\033[91mPermission denied while writing to file!\033[0m")
#         else:
#             print("\033[91mGiven data is not a bytes!\033[0m")

def write_raw_binary(filename, binary):
    if all(bit in "01" for bit in binary):
        padding = (-len(binary)) % 8
        binary = binary + "0" * padding

        data = int(binary, 2).to_bytes(len(binary) // 8, "big")

        with open(filename, "wb") as f:
            f.write(data)

        print(f"Written a binary to file -> {filename}")
    else:
        print(f"\033[91mInvalid binary input -> {binary}\033[0m")

# Testing
# if __name__ == '__main__':
    # read_bin("../../../../../GNU/QJR/QJRhex/Files/boot.bin")
    # read_bin("../../../../../GNU/QJR/QJRhex/Files/endless-installer.exe")
    # read_bin("../../../../../GNU/QJR/QJRhex/Files/kernel.elf")
    # read_bin("../../../../../GNU/QJR/QJRhex/Files/python.o")
    # read_bin("../../../../../GNU/QJR/QJRhex/Files/System.dll")

    # write_bin("hello.bin", b"00110110", db, "admin")
    # write_raw_binary("data.bin", "00110101")
    # read_bin("data.bin")