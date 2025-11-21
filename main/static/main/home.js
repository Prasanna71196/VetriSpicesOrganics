// Slider: fade images one by one on the right side
document.addEventListener('DOMContentLoaded', () => {
    const slides = document.querySelectorAll('.slider-img');
    if (!slides.length) {
        return;
    }

    let idx = 0;

    function showSlide(newIdx) {
        slides.forEach((slide, i) => {
            slide.classList.toggle('active', i === newIdx);
        });
    }

    // show first slide immediately
    showSlide(0);

    // change slide every 1.5 seconds
    setInterval(() => {
        idx = (idx + 1) % slides.length;
        showSlide(idx);
    }, 1500);
});

// Theme toggle: dark <-> light
document.addEventListener('DOMContentLoaded', () => {
    const themeBtn = document.querySelector('.theme-toggle');
    const themeIcon = document.querySelector('.theme-icon');

    if (themeBtn && themeIcon) {
        themeBtn.addEventListener('click', function () {
            document.body.classList.toggle('light-theme');
            if (document.body.classList.contains('light-theme')) {
                themeIcon.style.background =
                    'linear-gradient(135deg, #222 60%, #ffeb3b 40%)';
            } else {
                themeIcon.style.background =
                    'linear-gradient(135deg, #ffeb3b 60%, #283E51 40%)';
            }
        });
    }
});

// Product filters: search, type, category, price
document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const typeSelect = document.getElementById('typeSelect');
    const categorySelect = document.getElementById('categorySelect');
    const minPriceInput = document.getElementById('minPrice');
    const maxPriceInput = document.getElementById('maxPrice');
    const priceLabel = document.getElementById('priceLabel');
    const applyBtn = document.getElementById('applyFiltersBtn');
    const products = document.querySelectorAll('#productsContainer .product-card');

    if (!products.length || !searchInput || !typeSelect || !categorySelect ||
        !minPriceInput || !maxPriceInput || !priceLabel || !applyBtn) {
        return;
    }

    function updatePriceLabel() {
        const minVal = Math.min(parseInt(minPriceInput.value), parseInt(maxPriceInput.value));
        const maxVal = Math.max(parseInt(minPriceInput.value), parseInt(maxPriceInput.value));
        priceLabel.textContent = `${minVal} - ${maxVal}`;
    }

function applyFilters() {
    const searchVal = searchInput.value.trim().toLowerCase();
    const typeVal = typeSelect.value;
    const catVal = categorySelect.value;
    const minVal = Math.min(parseFloat(minPriceInput.value), parseFloat(maxPriceInput.value));
    const maxVal = Math.max(parseFloat(minPriceInput.value), parseFloat(maxPriceInput.value));

    products.forEach(card => {
        const name = card.dataset.name || '';
        const type = card.dataset.type || '';
        const cat = card.dataset.category || '';
        const price = parseFloat(card.dataset.price || '0');

        let visible = true;

        if (searchVal && !name.includes(searchVal)) {
            visible = false;
        }
        if (typeVal !== 'all' && type !== typeVal) {
            visible = false;
        }
        if (catVal !== 'all' && cat !== catVal) {
            visible = false;
        }
        if (isFinite(minVal) && price < minVal) {
            visible = false;
        }
        if (isFinite(maxVal) && price > maxVal) {
            visible = false;
        }

        card.style.display = visible ? '' : 'none';
    });
}


    updatePriceLabel();

    // Live search and live slider updates
    searchInput.addEventListener('input', applyFilters);
    typeSelect.addEventListener('change', applyFilters);
    categorySelect.addEventListener('change', applyFilters);
    minPriceInput.addEventListener('input', () => {
        updatePriceLabel();
        applyFilters();
    });
    maxPriceInput.addEventListener('input', () => {
        updatePriceLabel();
        applyFilters();
    });

    // Apply button (optional, still keep)
    applyBtn.addEventListener('click', applyFilters);
});

// Product size switcher inside each card
document.addEventListener('DOMContentLoaded', () => {
    const productCards = document.querySelectorAll('.product-card');

    productCards.forEach(card => {
        const imageEl = card.querySelector('[data-role="variant-image"]');
        const titleEl = card.querySelector('[data-role="variant-title"]');
        const descEl = card.querySelector('[data-role="variant-desc"]');
        const priceEl = card.querySelector('[data-role="variant-price"]');
        const ratingEl = card.querySelector('[data-role="variant-rating"]');
        const sizeButtons = card.querySelectorAll('.size-pill');

        if (!imageEl || !titleEl || !descEl || !priceEl || !sizeButtons.length) {
            return;
        }

        sizeButtons.forEach(btn => {
    btn.addEventListener('click', () => {
        sizeButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const newTitle = btn.dataset.title;
        const newDesc = btn.dataset.desc;
        const newPrice = btn.dataset.price;
        const newImage = btn.dataset.image;
        const newRating = btn.dataset.rating;

        titleEl.textContent = newTitle;
        descEl.textContent = newDesc;
        priceEl.textContent = newPrice;
        imageEl.src = newImage;

        if (ratingEl && newRating) {
            ratingEl.textContent = `${newRating} ★`;
        }

        // Update card's data attributes for filters
        card.dataset.name = newTitle.toLowerCase();
        card.dataset.price = newPrice;
    });
});

    });
});
