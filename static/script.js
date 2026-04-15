async function generate() {
    const question = document.getElementById("question").value;
    const output = document.getElementById("output");
    const loading = document.getElementById("loading");
    const submitBtn = document.getElementById("submit-btn");

    if (!question) {
        output.style.display = 'block';
        output.innerText = "Please enter a question to receive guidance.";
        return;
    }

    // UI state: Loading
    loading.classList.remove("hidden");
    output.innerText = "";
    output.style.display = 'none';
    submitBtn.disabled = true;
    submitBtn.style.opacity = '0.5';

    try {
        const res = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ question })
        });

        const data = await res.json();
        
        // Hide loading and show output
        loading.classList.add("hidden");
        output.style.display = 'block';
        
        // Render markdown using marked.js
        // Robust check for various versions of marked
        if (typeof marked !== 'undefined') {
            // marked.parse is the standard for modern versions
            output.innerHTML = marked.parse(data.response);
        } else {
            // If library fails, do a very basic cleanup and show
            console.error("Markdown library 'marked' is not loaded.");
            const fallback = data.response
                .replace(/###\s+(.*)/g, '<h3>$1</h3>')
                .replace(/\*\*(.*)\*\*/g, '<strong>$1</strong>')
                .replace(/\n/g, '<br>');
            output.innerHTML = fallback;
        }

    } catch (error) {
        loading.classList.add("hidden");
        output.style.display = 'block';
        output.innerText = "An error occurred while consulting the AI. Please check your connection.";
        console.error("fetch error:", error);
    } finally {
        submitBtn.disabled = false;
        submitBtn.style.opacity = '1';
    }
}
