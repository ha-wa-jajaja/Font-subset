const dict = require("../data/font_dictionary.json");

const a = dict.Taiwan;

const m = [
    "zh_TW-creamfont-2-1-Regular",
    "zh_TW-jf-jinxuan-3-1-Bold",
    "zh_TW-StarLoveMarker",
];

const missingPair = m.map((f) => {
    return { class: f, real: a[f.substring(6)] };
});

console.log(missingPair);
