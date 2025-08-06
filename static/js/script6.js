// Get modal elements
const modal = document.getElementById("productModal");
const modalImage = document.getElementById("modalImage");
const modalTitle = document.getElementById("modalTitle");
const closeModal = document.querySelector(".close");
const addToCartBtn = document.getElementById("addToCartButton");

// Cart array to store selected items
let cart = [];

// Function to open modal with product details
function openModal(imageSrc, title) {
    modal.style.display = "block";
    modalImage.src = imageSrc;
    modalTitle.innerText = title;
}

// Close modal function
closeModal.onclick = function () {
    modal.style.display = "none";
};

// Close modal when clicking outside of it
window.onclick = function (event) {
    if (event.target === modal) {
        modal.style.display = "none";
    }
};

// Add to Cart function
addToCartBtn.onclick = function () {
    const product = {
        image: modalImage.src,
        title: modalTitle.innerText,
    };
    cart.push(product);
    alert(`${modalTitle.innerText} has been added to your cart.`);
    modal.style.display = "none";
};

// Add click event listeners to each product image
document.querySelectorAll(".dryfuitsimages img").forEach(img => {
    img.addEventListener("click", function () {
        const productTitle = this.parentNode.textContent.trim();
        openModal(this.src, productTitle);
    });
});
