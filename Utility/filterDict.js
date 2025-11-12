function filterObjectByKeys(keys, obj) {
    return keys.reduce((filteredObj, key) => {
        if (key in obj) {
            filteredObj[key] = obj[key];
        }
        return filteredObj;
    }, {});
}
