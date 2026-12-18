from pathlib import Path

def save_analysation(message_format:str, 
filename:str="analysation.txt"):
    with open(filename, 'w') as f:
        f.write(message_format)

def saveing_analysation_name(message_format:str):
    while True:
        filename = str(input("Enter filename: "))
        file_check = verifiy_filename(filename)
        if "Filename cannot be empty." == file_check:
            print(file_check)
            continue
        elif "Invalid filename. Please use a .txt file." == file_check:
            print(file_check)
            continue
        elif "Invalid filename. Please avoid using special characters. except for path characters." == file_check:
            print(file_check)
            continue
        elif "file path detected" == file_check:
            path = Path.home() / filename
            filename = str(path)
            print(f"File path detected. Saving to: {filename}")
        elif "when making file path please do not start with / as this will be added automatically to the file path" == file_check:
            print(file_check)
            continue
        elif "Invalid filename. Please avoid using blank spaces." == file_check:
            print(file_check)
            continue
        elif "Invalid filename. Please use a filename with less than 255 characters." == file_check:
            print(file_check)
            continue
        break

    save_analysation(message_format, filename)

def verifiy_filename(filename:str):
    path = ""
    if not filename:
        return "Filename cannot be empty."
    elif not filename.endswith(".txt"):
        return "Invalid filename. Please use a .txt file."
    elif any([char in filename for char in r'<>:"\|?*']):
        return "Invalid filename. Please avoid using special characters. except for path characters."
    if any([char in filename for char in r'/']):
        path = "file path detected"
    if filename.startswith("/"):
        return "when making file path please do not start with / as this will be added automatically to the file path"
    if any([char in filename for char in r' ']):
        return "Invalid filename. Please avoid using blank spaces."
    if len(filename) > 255:
        return "Invalid filename. Please use a filename with less than 255 characters."
    if path == "file path detected":
        return path

