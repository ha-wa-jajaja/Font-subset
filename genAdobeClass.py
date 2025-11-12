import json
adobeFonts = ['KozMinPr6N', 'Klee','TsukuARdGothicStd', 'ARFangXinShuH7B5Std', 'ShipporiMincho','KozGoPro','KozMinPro','KozGoPr6N']

adobeConversion = {
    'KozMinPr6N':{
        'family': ' kozuka-mincho-pr6n, serif',
        'ExtraLight': 200,
        'Light': 300,
        'Regular':400,
        'Medium':500,
        'Bold':600,
        'Heavy':700
    },
    'Klee':{
        'family': 'fot-klee-pro, sans-serif',
        'Medium':500,
        'DemiBold':600,
    },
    'TsukuARdGothicStd':{
        'family': 'fot-tsukuardgothic-std, sans-serif',
        'Regular':400,
        'Bold':700,
    },
    'ARFangXinShuH7B5Std':{
        'family': 'ar-fangxinshuh7b5std, sans-serif',
        'HV': 900
    },
    'ShipporiMincho':{
        'family': 'shippori-mincho, sans-serif',
        'Regular':400,
        'Medium':500,
        'SemiBold':600,
        'Bold':700,
        'Heavy':800
    },
    'KozGoPro':{
        'family': 'kozuka-gothic-pro, sans-serif',
        'Normal':400,
        'Heavy':900
    },
    'KozMinPro':{
        'family': 'kozuka-mincho-pro, serif',
        'Light':300,
        'Regular':400,
        'Heavy':900
    },
    'KozGoPr6N':{
        'family': 'kozuka-gothic-pr6n, sans-serif',
        'ExtraLight':200,
        'Light':300,
        'Regular':400,
    },
}

def load_dictionary(dict_path):
    with open(dict_path, 'r', encoding='utf-8') as file:
        return json.load(file)

def generate_adobe(output_css_path):
    dict_path = './data/font_dictionary.json'
    dict = load_dictionary(dict_path)

    langMap = { 'Taiwan': "zh_TW", 'Japan': "ja", "United States": "en" }
    css_content = ""

    for lang, fontPairs in dict.items():
        localeCode = langMap[lang]
        for fontName, realFont in fontPairs.items():
            if realFont.split('-')[0] not in adobeFonts:
                continue
            if not adobeConversion.get(realFont.split('-')[0]).get(realFont.split('-')[1]):
                continue
            print(realFont)
            css_content += f"""
                .{(localeCode + "-" + fontName).replace(".","-")} {{
                    font-family: '{adobeConversion[realFont.split('-')[0]]['family']}';
                    font-weight: {adobeConversion[realFont.split('-')[0]][realFont.split('-')[1]]};
                    font-style: normal;
                }}
            """

        

    with open(output_css_path, 'w', encoding='utf-8') as css_file:
        css_file.write(css_content)

    print(f"CSS file saved to {output_css_path}")

def main():
   
    # subsets_dir = './subsets'
    output_css_path = './gen/adobe-fonts.css'

    generate_adobe(output_css_path)

if __name__ == "__main__":
    main()