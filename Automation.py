import os
import shutil
from datetime import datetime

def create_folder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Folder created: {folder_path}")
    else:
        print(f"Folder already exists: {folder_path}")


def get_unique_filename(destination, filename):
    name, extension = os.path.splitext(filename)
    new_filename = filename
    counter = 1

    while os.path.exists(os.path.join(destination, new_filename)):
        new_filename = f"{name}_{counter}{extension}"
        counter += 1

    return new_filename


def move_jpg_files(source, destination):

    moved_files = []
    failed_files = []

    try:
        if not os.path.exists(source):
            print("Source folder does not exist!")
            return

        create_folder(destination)

        files = os.listdir(source)

        jpg_files = [
            file for file in files
            if file.lower().endswith((".jpg", ".jpeg"))
            and os.path.isfile(os.path.join(source, file))
        ]

        if not jpg_files:
            print("No JPG files found!")
            return

        print("\nStarting File Automation...\n")

        for filename in jpg_files:

            source_path = os.path.join(source, filename)

            unique_name = get_unique_filename(
                destination, filename
            )

            destination_path = os.path.join(
                destination, unique_name
            )

            try:
                shutil.move(source_path, destination_path)

                moved_files.append(unique_name)

                print(f"Moved: {filename} -> {unique_name}")

            except Exception as error:
                failed_files.append(filename)
                print(f"Failed: {filename} - {error}")

        print("\n----- AUTOMATION SUMMARY -----")

        print(f"Total JPG files found: {len(jpg_files)}")
        print(f"Successfully moved: {len(moved_files)}")
        print(f"Failed files: {len(failed_files)}")

        print("\nMoved Files:")

        for file in moved_files:
            print(f"- {file}")

        if failed_files:
            print("\nFailed Files:")
            for file in failed_files:
                print(f"- {file}")

        save_log(moved_files, failed_files)

    except Exception as error:
        print(f"An error occurred: {error}")


def save_log(moved, failed):

    with open("automation_log.txt", "a") as log:

        log.write("\n--- Automation Report ---\n")
        log.write(f"Date: {datetime.now()}\n")

        log.write(f"Files Moved: {len(moved)}\n")

        for file in moved:
            log.write(f"Moved: {file}\n")

        log.write(f"Files Failed: {len(failed)}\n")

        for file in failed:
            log.write(f"Failed: {file}\n")

    print("\nAutomation log saved successfully!")


if __name__ == "__main__":

    print("================================")
    print("       JPG FILE ORGANIZER")
    print("================================")

    source_folder = "Source_Folder"
    destination_folder = "JPG_Files"

    move_jpg_files(source_folder, destination_folder)

    print("\nAutomation Completed!")