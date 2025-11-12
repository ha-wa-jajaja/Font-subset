import json
import os

def load_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return json.load(file)

font_dictionary = load_json("./data/font_dictionary.json")
ja = load_json("./data/ja.json")
zh_TW = load_json("./data/zh_TW.json")
en = load_json("./data/en.json")

lang_locale_map = {'Japan': ja, 'Taiwan': zh_TW, 'en': en}

white_lists = {}
for lang, lang_fonts_dict in font_dictionary.items():
    for font, real_font in lang_fonts_dict.items():
        text = lang_locale_map[lang].get(font, "")
        text_array = [char for char in text if char != " "]
        
        if real_font in white_lists:
            white_lists[real_font] = list(set(white_lists[real_font] + text_array))
        else:
            white_lists[real_font] = list(set(text_array))

white_list_string = json.dumps(white_lists, indent=4, ensure_ascii=False)
output_path = "./gen/whiteLists.json"
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, 'w', encoding='utf-8') as file:
    file.write(white_list_string)

print("JSON file has been saved.")
