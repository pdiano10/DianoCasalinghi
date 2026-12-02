function openLoginModal() {
    document.getElementById('loginModal').classList.add('active');
}

function closeLoginModal() {
    document.getElementById('loginModal').classList.remove('active');
}

function openProductModal(id = '', nome = '', desc = '', prezzo = '', qty = '', imgUrl = '') {
    const modal = document.getElementById('productModal');
    const title = document.getElementById('modalTitle');
    
    document.getElementById('productId').value = id;
    document.getElementById('productName').value = nome;
    document.getElementById('productDesc').value = desc;
    document.getElementById('productPrice').value = prezzo;
    document.getElementById('productQty').value = qty;
    document.getElementById('productImage').value = '';

    if (id) {
        title.textContent = "Modifica Prodotto";
        document.getElementById('imagePreview').src = imgUrl || "https://placeholder.com";
    } else {
        title.textContent = "Nuovo Prodotto";
        document.getElementById('imagePreview').src = "https://placeholder.com";
    }

    modal.classList.add('active');
}

function closeProductModal() {
    document.getElementById('productModal').classList.remove('active');
}

function previewImage(event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function(e) {
            document.getElementById('imagePreview').src = e.target.result;
        };
        reader.readAsDataURL(file);
    }
}

function filterProducts() {
    const query = document.getElementById('searchInput').value.toLowerCase().trim();
    const cards = document.querySelectorAll('.product-card');
    const noResults = document.getElementById('noResultsMessage');
    const countBadge = document.getElementById('productCount');
    let visibleCount = 0;

    cards.forEach(card => {
        const name = card.getAttribute('data-name') || '';
        const desc = card.getAttribute('data-desc') || '';

        if (name.includes(query) || desc.includes(query)) {
            card.style.display = 'flex';
            visibleCount++;
        } else {
            card.style.display = 'none';
        }
    });

    if (countBadge) {
        countBadge.textContent = visibleCount === 1 ? '1 Prodotto' : `${visibleCount} Prodotti`;
    }

    if (noResults && cards.length > 0) {
        noResults.style.display = visibleCount === 0 ? 'block' : 'none';
    }
}
