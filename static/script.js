function startLive() {
    fetch("/live");
}

document.getElementById("uploadForm").onsubmit = function(e) {
    e.preventDefault();

    let file = document.getElementById("videoFile").files[0];
    let formData = new FormData();
    formData.append("video", file);

    fetch("/video", {
        method: "POST",
        body: formData
    });
};
