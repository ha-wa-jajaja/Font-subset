const dict = require("../data/font_dictionary.json");

const a = dict.Japan;

const m = [
    "ja-851MkPOP",
    "ja-CP-Font",
    "ja-KozGoPr6N-Bold",
    "ja-KozGoPr6N-Heavy",
    "ja-KozGoPr6N-Medium",
    "ja-KozGoPr6N-Medium",
    "ja-KozGoPro-Bold",
    "ja-KozGoPro-Medium",
    "ja-KozGoPro-Regular",
    "ja-KozMinPro-Bold",
    "ja-KozMinPro-Medium",
    "ja-StarLoveMarker",
    "ja-Tanuki-Permanent-Marker",
];

const missingPair = m.map((f) => {
    return { class: f, real: a[f.substring(3)] };
});

console.log(missingPair);
