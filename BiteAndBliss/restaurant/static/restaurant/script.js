
// SELECT ELEMENTS
console.log("sukeshni");

const filterButtons = document.querySelectorAll(".filter-btn");
const foodCards = document.querySelectorAll(".food-card");

const cartButtons = document.querySelectorAll(".add-btn");
const cartCount = document.getElementById("cartCount");
const cartModal = document.getElementById("cartModal");
const cartButton = document.getElementById("cartButton");
const closeCart = document.getElementById("closeCart");

const cartItems = document.getElementById("cartItems");
const cartTotal = document.getElementById("cartTotal");

const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

const checkoutBtn = document.getElementById("checkoutBtn");


// MENU FILTERING

filterButtons.forEach(button => {

    button.addEventListener("click", () => {

        // Remove active class from all buttons
        filterButtons.forEach(btn => {
            btn.classList.remove("active");
        });

        // Add active class to clicked button
        button.classList.add("active");

        const category = button.dataset.category;

        foodCards.forEach(card => {

            if (category === "all" || card.dataset.category === category) {
                card.style.display = "block";
            } else {
                card.style.display = "none";
            }

        });

    });

});


// SHOPPING CART

let cart = [];


// ADD TO CART

cartButtons.forEach(button => {

    button.addEventListener("click", () => {

        const name = button.dataset.name;
        const price = Number(button.dataset.price);

        cart.push({
            name: name,
            price: price
        });

        updateCart();

    });

});


// UPDATE CART

function updateCart() {

    // Update cart count
    cartCount.textContent = cart.length;

    // Clear previous cart items
    cartItems.innerHTML = "";

    let total = 0;

    if (cart.length === 0) {

        cartItems.innerHTML = `
            <p class="empty-cart">Your cart is empty. Add something delicious!</p>
        `;

    }

    cart.forEach((item, index) => {

        total += item.price;

        const cartItem = document.createElement("div");

        cartItem.classList.add("cart-item");

        cartItem.innerHTML = `
            <div>
                <strong>${item.name}</strong>
                <p>₹${item.price}</p>
            </div>

            <button class="remove-btn" data-index="${index}">
                Remove
            </button>
        `;

        cartItems.appendChild(cartItem);

    });

    // Update total amount
    cartTotal.textContent = total;

    // REMOVE ITEMS

    document.querySelectorAll(".remove-btn").forEach(button => {

        button.addEventListener("click", () => {

            const index = Number(button.dataset.index);

            cart.splice(index, 1);

            updateCart();

        });

    });

}


// OPEN CART

cartButton.addEventListener("click", () => {

    cartModal.classList.add("show");

    updateCart();

});


// CLOSE CART

closeCart.addEventListener("click", () => {

    cartModal.classList.remove("show");

});


// CLOSE CART WHEN CLICKING OUTSIDE

cartModal.addEventListener("click", (event) => {

    if (event.target === cartModal) {
        cartModal.classList.remove("show");
    }

});


// CHECKOUT

checkoutBtn.addEventListener("click", () => {

    if (cart.length === 0) {

        alert("Your cart is empty!");

        return;

    }

    alert("Thank you for choosing Bite & Bliss! Your demo order has been placed.");

    cart = [];

    updateCart();

    cartModal.classList.remove("show");

});


// MOBILE NAVIGATION

menuToggle.addEventListener("click", () => {

    navLinks.classList.toggle("show");

});


// CLOSE MOBILE MENU AFTER CLICKING A LINK

document.querySelectorAll(".nav-links a").forEach(link => {

    link.addEventListener("click", () => {

        navLinks.classList.remove("show");

    });

});
