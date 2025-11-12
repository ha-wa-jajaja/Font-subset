const fontUsingDefault = Array.from(document.querySelectorAll(".font-option"))
    .filter((element) => {
        return window
            .getComputedStyle(element)
            .getPropertyValue("font-family")
            .includes("Roboto");
    })
    .map((element) => {
        return Array.from(element.classList).find((cls) =>
            cls.includes("zh_TW")
        );
    });

// m.map(f => { return {[f]:a[f.substring(3)]}})
