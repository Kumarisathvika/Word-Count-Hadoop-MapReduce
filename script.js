
function runMapReduce() {

    let text = document.getElementById("inputText").value;

    if (!text.trim()) {
        alert("Please enter some text!");
        return;
    }

    // MAPPER
    let words = text.toLowerCase().match(/[a-z0-9]+/g) || [];

    let mapper = words.map(word => word + " 1");

    document.getElementById("mapperOutput").textContent =
        mapper.join("\n");

    // SHUFFLE AND SORT
    let grouped = {};

    words.forEach(word => {
        if (!grouped[word]) {
            grouped[word] = [];
        }
        grouped[word].push(1);
    });

    let sortedWords = Object.keys(grouped).sort();

    let shuffle = sortedWords.map(word =>
        word + " → " + grouped[word].join(", ")
    );

    document.getElementById("shuffleOutput").textContent =
        shuffle.join("\n");

    // REDUCER
    let reducer = sortedWords.map(word =>
        word + " : " + grouped[word].reduce((a, b) => a + b, 0)
    );

    document.getElementById("reducerOutput").textContent =
        reducer.join("\n");
}
