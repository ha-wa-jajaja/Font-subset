function getRealPairs(targets, all) {
    // exclude lang prefix
    const keysToKeep = targets.map((x) => x.split("-").slice(1).join("-"));
    return Object.keys(all)
        .filter((key) => keysToKeep.includes(key.replaceAll(".", "-")))
        .reduce((newObj, key) => {
            newObj[key] = all[key];
            return newObj;
        }, {});
}

function getMissingPairs() {
    const resKeys = Object.keys(res);
    const realTarget = tw.map((x) => x.split("-").slice(1).join("-"));
    realTarget.filter(
        (tar) => !resKeys.map((key) => key.replaceAll(".", "-")).includes(tar)
    );
}
