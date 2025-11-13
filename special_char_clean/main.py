import argparse
import os
import re


def remove_special_characters(text):
    """
    Removes special characters from a string, keeping only alphanumeric
    characters and spaces.
    """
    return re.sub(r"[^a-zA-Z0-9\s]", "", text)


def process_file(input_file_path, output_file_path):
    """
    Reads a file, removes special characters, and writes the modified
    content to a new file.
    """
    try:
        with open(input_file_path, "r", encoding="utf-8") as f:
            content = f.read()
        modified_content = remove_special_characters(content)
        with open(output_file_path, "w", encoding="utf-8") as f:
            f.write(modified_content)
        print(f"Processed '{input_file_path}' -> '{output_file_path}'")
    except Exception as e:
        print(f"Error processing file '{input_file_path}': {e}")


def process_folder(input_folder, output_folder):
    """
    Processes all files in a folder, removing special characters and
    saving the modified files to an output folder.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    for filename in os.listdir(input_folder):
        input_file_path = os.path.join(input_folder, filename)
        if os.path.isfile(input_file_path):
            output_file_path = os.path.join(output_folder, filename)
            process_file(input_file_path, output_file_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Remove special characters from files in a folder."
    )
    parser.add_argument(
        "input_folder", help="The path to the folder containing files to process."
    )
    parser.add_argument(
        "output_folder",
        help="The path to the folder where modified files will be saved.",
    )
    args = parser.parse_args()

    process_folder(args.input_folder, args.output_folder)
