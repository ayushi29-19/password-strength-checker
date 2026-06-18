function togglePassword() {

    let password =
    document.getElementById("password");

    if (password.type === "password") {

        password.type = "text";

    } else {

        password.type = "password";
    }
}


async function checkPassword() {

    let password =
    document.getElementById("password").value;

    if (password.length === 0) {

        alert("⚠️ Please enter a password first!");

        return;
    }

    let response = await fetch("/check", {

        method: "POST",

        headers: {
            "Content-Type":
            "application/x-www-form-urlencoded"
        },

        body:
        `password=${encodeURIComponent(password)}`
    });

    let data = await response.json();

    let result =
    document.getElementById("result");

    let meter =
    document.getElementById("meter");

    let suggestions =
    document.getElementById("suggestions");

    let reuseWarning =
    document.getElementById("reuseWarning");

    suggestions.innerHTML = "";

    reuseWarning.innerHTML = "";

    // Strength Result

    if (data.strength === "Weak") {

        result.innerHTML =
        "❌ Password Strength: Weak";

        meter.className = "weak";

    }

    else if (data.strength === "Medium") {

        result.innerHTML =
        "⚠️ Password Strength: Medium";

        meter.className = "medium";

    }

    else {

        result.innerHTML =
        "✅ Password Strength: Strong";

        meter.className = "strong";
    }


    // Password Reuse Detection

    if (data.reused === true) {

        reuseWarning.innerHTML =
        "🚨 Warning: This password has already been used before!";

        reuseWarning.className =
        "reuse-warning";
    }


    // Suggestions

    data.suggestions.forEach(function(item) {

        let li =
        document.createElement("li");

        li.innerHTML =
        "💡 " + item;

        suggestions.appendChild(li);
    });
}