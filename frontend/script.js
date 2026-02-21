const API_URL = 'http://127.0.0.1:8000';

// Загрузка всех товаров
async function loadProducts() {
    const loadingEl = document.getElementById('loading');
    const errorEl = document.getElementById('error');
    const productsEl = document.getElementById('products');

    try {
        const response = await fetch(`${API_URL}/products/all`);
        
        if (!response.ok) {
            throw new Error('Ошибка загрузки товаров');
        }

        const products = await response.json();
        
        loadingEl.style.display = 'none';
        
        if (products.length === 0) {
            productsEl.innerHTML = '<p>Товары не найдены</p>';
            return;
        }

        productsEl.innerHTML = products.map(product => `
            <div class="product-card" onclick="showProductDetails(${product.id})">
                <img src="${API_URL}/${product.image_url}" 
                     alt="${product.name}" 
                     class="product-image"
                     onerror="this.src='https://via.placeholder.com/300x300?text=No+Image'">
                <div class="product-info">
                    <h3 class="product-name">${product.name}</h3>
                    <p class="product-description">${product.description || 'Описание отсутствует'}</p>
                    <div class="product-price">${product.price.toFixed(2)} ₽</div>
                </div>
            </div>
        `).join('');

    } catch (error) {
        loadingEl.style.display = 'none';
        errorEl.style.display = 'block';
        errorEl.textContent = `Ошибка: ${error.message}. Убедитесь, что сервер запущен на ${API_URL}`;
    }
}

// Показать детали товара
async function showProductDetails(productId) {
    const modal = document.getElementById('modal');
    const modalBody = document.getElementById('modal-body');

    try {
        const response = await fetch(`${API_URL}/products/get/${productId}`);
        
        if (!response.ok) {
            throw new Error('Товар не найден');
        }

        const product = await response.json();
        
        modalBody.innerHTML = `
            <img src="${API_URL}/${product.image_url}" 
                 alt="${product.name}" 
                 class="modal-image"
                 onerror="this.src='https://via.placeholder.com/600x400?text=No+Image'">
            <h2 class="modal-title">${product.name}</h2>
            <span class="modal-category">${product.category.name}</span>
            <p class="modal-description">${product.description || 'Описание отсутствует'}</p>
            <div class="modal-price">${product.price.toFixed(2)} ₽</div>
        `;
        
        modal.style.display = 'block';

    } catch (error) {
        alert(`Ошибка: ${error.message}`);
    }
}

// Закрытие модального окна
document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('modal');
    const closeBtn = document.querySelector('.close');

    closeBtn.onclick = () => {
        modal.style.display = 'none';
    };

    window.onclick = (event) => {
        if (event.target === modal) {
            modal.style.display = 'none';
        }
    };

    // Загрузка товаров при загрузке страницы
    loadProducts();
});
