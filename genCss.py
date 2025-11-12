import os
import json
from genAdobeClass import adobeFonts

def load_dictionary(dict_path):
    with open(dict_path, 'r', encoding='utf-8') as file:
        return json.load(file)

def generate_css(output_css_path):
    dict_path = './data/font_dictionary.json'
    dict = load_dictionary(dict_path)

    langMap = { 'Taiwan': "zh_TW", 'Japan': "ja", "United States": "en" }
    css_content = ""
    exceptions = ""

    for lang, fontPairs in dict.items():
        localeCode = langMap[lang]
        for fontName, realFont in fontPairs.items():
            if realFont.split('-')[0] in adobeFonts: 
                exceptions += f"{realFont} : Adobe\n"
                continue
            if not os.path.isfile(f"./gen/subsets/{realFont}_subset.woff2"):
                exceptions += f"{realFont} : No Font\n"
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

        
    with open("./gen/css-missing.txt", 'w', encoding='utf-8') as cssMissing:
        cssMissing.write(exceptions)
    with open(output_css_path, 'w', encoding='utf-8') as css_file:
        css_file.write(css_content)

    print(f"CSS file saved to {output_css_path}")

def main():
   
    # subsets_dir = './subsets'
    output_css_path = './gen/fonts.css'

    generate_css(output_css_path)

if __name__ == "__main__":
    main()
