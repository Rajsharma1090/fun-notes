
const filename = document.getElementById("filename");
const content = document.getElementById("content");
const operation = document.getElementById("operation");
const newFilename = document.getElementById("newFilename");
const result = document.getElementById("result");
const fileList = document.getElementById("fileList");

async function performAction(action) {
    const name = filename.value.trim();

    if (!name) {
        result.textContent = "Please enter a file name.";
        return;
    }

    const payload = {
        action: action,
        filename: name
    };

    if (action === "create") {
        payload.content = content.value;
    }

    if (action === "update") {
        payload.operation = operation.value;

        if (operation.value === "rename") {
            payload.new_filename = newFilename.value.trim();
        } else {
            payload.content = content.value;
        }
    }

    if (action === "delete") {
        if (!confirm("Are you sure you want to delete this file?")) {
            return;
        }
    }

    result.textContent = "Processing...";

    try {
        const response = await fetch("/api/action", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        result.textContent = data.output || "No output.";

        if (!response.ok) {
            result.textContent = "Error: " + result.textContent;
        }

        loadFiles();

    } catch (error) {
        result.textContent =
            "Cannot connect to Python server. Please run app.py.";
    }
}

document.querySelectorAll("[data-action]").forEach(button => {
    button.addEventListener("click", () => {
        performAction(button.dataset.action);
    });
});

async function loadFiles() {
    try {
        const response = await fetch("/api/files");
        const data = await response.json();

        fileList.innerHTML = "";

        if (!data.files || data.files.length === 0) {
            fileList.textContent = "No saved files yet.";
            return;
        }

        data.files.forEach(name => {
            const item = document.createElement("li");
            item.textContent = name;
            fileList.appendChild(item);
        });

    } catch (error) {
        fileList.textContent = "Unable to load files.";
    }
}

document.getElementById("refreshFiles")
    .addEventListener("click", loadFiles);

loadFiles();
