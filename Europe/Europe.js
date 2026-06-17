const sidebar = document.getElementById("mySidebar");
const hamburger = document.getElementById("hamburger");

hamburger.addEventListener("click", () => {
    if (sidebar.style.width === "250px") {
        sidebar.style.width = "0";
    } else {
        sidebar.style.width = "250px";
    }
});