function toggleModal(id) {
    const modal = document.getElementById(id);
    modal.classList.toggle('hidden');
    modal.classList.toggle('flex');
}

function openAddModal() {
    document.getElementById('modal-title').textContent = "Nuovo Prodotto";
    document.getElementById('product-form').action = "/aggiungi";
    document.getElementById('form-nome').value = "";
    document.getElementById('form-desc').value = "";
    document.getElementById('form-prezzo').value = "";
    document.getElementById('form-qta').value = "";
    toggleModal('product-modal');
}

function openEditModal(id, nome, desc, prezzo, qta) {
    document.getElementById('modal-title').textContent = "Modifica Prodotto";
    document.getElementById('product-form').action = "/modifica/" + id;
    document.getElementById('form-nome').value = nome;
    document.getElementById('form-desc').value = desc;
    document.getElementById('form-prezzo').value = prezzo;
    document.getElementById('form-qta').value = qta;
    toggleModal('product-modal');
}
