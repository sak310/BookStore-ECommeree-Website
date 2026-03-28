// Initialize AOS Animation
AOS.init();

// Scroll to top button
let btn = document.getElementById("topBtn");

window.onscroll = function() {
    if (document.documentElement.scrollTop > 200) {
        btn.style.display = "block";
    } else {
        btn.style.display = "none";
    }
};

function scrollTopBtn() {
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Add to cart alert
document.querySelectorAll(".btn-primary").forEach(btn => {
    btn.addEventListener("click", () => {
        alert("Book added to cart 🛒");
    });
});

// Simple alert for actions
document.querySelectorAll(".glow-btn").forEach(btn => {
    btn.addEventListener("click", () => {
        console.log("Button clicked!");
    });
});

// Smooth page load animation
window.onload = () => {
    document.body.style.opacity = 1;
};

function togglePassword() {
    let p = document.getElementById("password");
    p.type = (p.type === "password") ? "text" : "password";
}
document.querySelector("input[type='file']").addEventListener("change", function(e) {
    let file = e.target.files[0];
    let reader = new FileReader();

    reader.onload = function() {
        let img = document.getElementById("preview");
        img.src = reader.result;
        img.style.display = "block";
    }

    reader.readAsDataURL(file);
});

document.getElementById("searchBox").addEventListener("keyup", function() {
    let query = this.value;
    window.location.href = "/?q=" + query;
});