document.addEventListener("DOMContentLoaded", function () {

    const addButton = document.getElementById("add-product");
    const productContainer = document.getElementById("product-container");

    addButton.addEventListener("click", function () {

        const row = document.createElement("div");

        row.className = "product-row";

        row.innerHTML = `
            <br>

            <label>Product ID</label>

            <input
                type="text"
                name="product_id"
                required>

            <label>Quantity</label>

            <input
                type="number"
                name="quantity"
                min="1"
                required>

            <button type="button" class="remove-product">
                Remove
            </button>
        `;

        productContainer.appendChild(row);

    });

    productContainer.addEventListener("click", function (event) {

        if (event.target.classList.contains("remove-product")) {

            event.target.parentElement.remove();

        }

    });

});