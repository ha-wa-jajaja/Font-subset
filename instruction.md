-   Required files:

    -   **PLACE IN /data**
    -   `font_dictionary.json`
    -   font locale text i18n files: `en`, `ja`, `zh_TW`

-   How to use:
    -   run these three commands, one at a time:
    -   `python genWhiteList.py`
    -   `python genSubSets.py`
    -   `python genCss.py`
    -   You will get fonts.css, class name: `{locale} + fontName`
    -   And subset fonts in `./gen/subsets`
