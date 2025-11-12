import os
import json
from fontTools import subset
from fontTools.ttLib import TTFont

def load_whitelists(whitelist_path):
    with open(whitelist_path, 'r', encoding='utf-8') as file:
        return json.load(file)
    
def load_mismatch_table():
    with open('./data/mismatchTable.json', 'r', encoding='utf-8') as file:
        return json.load(file)

def find_font_files(fonts_dir):
    font_files = []
    for file in os.listdir(fonts_dir):
        if file.lower().endswith(('.ttf', '.otf', '.ttc')):
            font_files.append(os.path.join(fonts_dir, file))
    return font_files

def create_font_subset(input_font_path, output_font_path, characters):
    font = TTFont(input_font_path)
    subsetter = subset.Subsetter()
    subsetter.populate(text=characters)
    subsetter.subset(font)
    
    # Save the subset font as WOFF2
    output_font_path = output_font_path.replace('.ttf', '.woff2')
    font.flavor = 'woff2'
    
    font.save(output_font_path)
    return output_font_path

def get_name_by_id(name_table, name_id):
    for record in name_table.names:
        # raw_string = record.string
        # return f'${raw_string}'

        if record.nameID == name_id:
            raw_string = record.string
            print(f"Raw bytes for nameID {name_id}: {raw_string}")
            
            encodings = ['utf-16-be', 'utf-16-le', 'utf-8', 'latin-1']
            for encoding in encodings:
                try:
                    decoded_string = raw_string.decode(encoding)
                    print(f"Decoded with {encoding}: {decoded_string}")
                    # Check if the decoded string contains valid characters
                    if all('\u0000' <= char <= '\u007F' or '\u4E00' <= char <= '\u9FFF' for char in decoded_string):
                        return decoded_string
                except UnicodeDecodeError:
                    continue

            # Additional specific decodings
            try:
                decoded_string = raw_string.decode('big5')
                print(f"Decoded with big5: {decoded_string}")
                if all('\u0000' <= char <= '\u007F' or '\u4E00' <= char <= '\u9FFF' for char in decoded_string):
                    return decoded_string
            except UnicodeDecodeError:
                pass

            try:
                decoded_string = raw_string.decode('shift_jis')
                print(f"Decoded with shift_jis: {decoded_string}")
                if all('\u0000' <= char <= '\u007F' or '\u4E00' <= char <= '\u9FFF' for char in decoded_string):
                    return decoded_string
            except UnicodeDecodeError:
                pass

            # If all decoding attempts fail, return a placeholder with raw bytes for debugging
            return f"<unreadable name: {raw_string.hex()}>"
    return None

def get_similar_keys(obj, key):
    return next((k for k in obj.keys() if key in k), None)

def main():
    whitelist_path = './gen/whiteLists.json'
    fonts_dir = './font'
    subsets_dir = './gen/subsets'

    missing_fonts = ""


    # Ensure the subsets directory exists
    os.makedirs(subsets_dir, exist_ok=True)

    # Load the whitelists
    whitelists = load_whitelists(whitelist_path)

    # Find all font files in the fonts directory
    font_files = find_font_files(fonts_dir)

    mismatch_table = load_mismatch_table()

    output_missing_path = './gen/missing.txt'

    # Process each font file
    for font_file in font_files:

        font_file_name = os.path.splitext(os.path.basename(font_file))[0]
        font_name = font_file_name
        # print(font_file_name)
        # print("----------------------------------------")
        if not font_file_name in whitelists:
            font_name = mismatch_table.get(font_file_name)
            if not font_name:
                missing_fonts += f"{font_file_name} : missing font\n"
                continue
        # print(f"font name: {font_name}")

        if not font_name in whitelists:
            missing_fonts += f"{font_name} : missing in whitelist\n"
            continue
        characters_list = whitelists[font_name]
        characters = ''.join(characters_list)  # Join the list into a single string
        output_font_path = os.path.join(subsets_dir, f"{font_name}_subset.ttf")
        try:
            create_font_subset(font_file, output_font_path, characters)
        except Exception as e:
            print(e)
        
    with open(output_missing_path, 'w', encoding='utf-8') as missing_list:
        missing_list.write(missing_fonts)
                    

    


if __name__ == "__main__":
    main()
