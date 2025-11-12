import os
import json
from fontTools import subset
from fontTools.ttLib import TTFont

prefix = "ja"
missing = ['ja-mushin']

def load_whitelists(whitelist_path):
    with open(whitelist_path, 'r', encoding='utf-8') as file:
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
    dict_path = './data/font_dictionary.json'

    langMap = { 'Taiwan': "zh_TW", 'Japan': "ja", "United States": "en" }
    css_content = ""

    for lang, fontPairs in dict.items():
        localeCode = langMap[lang]
        for fontName, realFont in fontPairs.items():
            if realFont.split('-')[0] in adobeFonts: 
                continue
            if not os.path.isfile(f"./gen/subsets/{realFont}_subset.woff2"):
                continue
            css_content += f"""
                @font-face {{
                    font-family: '{realFont}';
                    src: url('~/assets/font-subset/{realFont}_subset.woff2') format('woff2');
                    font-weight: normal;
                    font-style: normal;
                    font-display: swap;
                }}

                .{(localeCode + "-" + fontName).replace(".","-")} {{
                    font-family: '{realFont}', sans-serif;
                }}
            """

        

    with open(output_css_path, 'w', encoding='utf-8') as css_file:
        css_file.write(css_content)

    print(f"CSS file saved to {output_css_path}")

def main():
    whitelist_path = './gen/whiteLists.json'
    fonts_dir = './font'
    subsets_dir = './gen/missing/subsets'
    css_path = './gen/missing/fonts.css'
    css_content = ""


    # Ensure the subsets directory exists
    os.makedirs(subsets_dir, exist_ok=True)

    # Load the whitelists
    whitelists = load_whitelists(whitelist_path)

    # Find all font files in the fonts directory
    font_files = find_font_files(fonts_dir)


    # Process each font file
    for font_file in font_files:

        font_file_name = os.path.splitext(os.path.basename(font_file))[0]

        real_missing = ['-'.join(parts[1:]) for parts in (v.split('-') for v in missing)]

        if not font_file_name in real_missing:
            continue

        characters_list = whitelists[font_file_name]
        characters = ''.join(characters_list)  # Join the list into a single string
        output_font_path = os.path.join(subsets_dir, f"{font_file_name}_subset.ttf")
        try:
            create_font_subset(font_file, output_font_path, characters)

            css_content += f"""
                @font-face {{
                    font-family: '{font_file_name}';
                    src: url('~/assets/font-subset/{font_file_name}_subset.woff2') format('woff2');
                    font-weight: normal;
                    font-style: normal;
                    font-display: swap;
                }}

                .{(prefix + "-" + font_file_name).replace(".","-")} {{
                    font-family: '{font_file_name}', sans-serif;
                }}
            """
        except Exception as e:
            print(e)

    with open(css_path, 'w', encoding='utf-8') as css_file:
        css_file.write(css_content)

    print(f"CSS file saved to {css_path}")

if __name__ == "__main__":
    main()
        
        