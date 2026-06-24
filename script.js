window.onload = function() {
    let resultText = document.getElementById("resultBox").innerText.toLowerCase();
    let box = document.getElementById("resultBox");

    if (resultText.includes("approved")) {
        box.classList.add("approved");
    } else {
        box.classList.add("rejected");
    }
};