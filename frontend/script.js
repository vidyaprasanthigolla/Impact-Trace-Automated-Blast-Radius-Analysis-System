function analyzeImpact() {
    const functionName = document.getElementById("functionName").value;

    fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            function: functionName
        })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            "Impacted Components: <br>" + data.impacted_components.join(", ");
    })
    .catch(err => {
        document.getElementById("result").innerText = "Error connecting to backend";
    });
}