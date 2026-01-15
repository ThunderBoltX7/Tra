document.addEventListener('DOMContentLoaded', function() {
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;
    themeToggle.addEventListener('click', function() {
        body.classList.toggle('dark');
        themeToggle.textContent = body.classList.contains('dark') ? '☀️' : '🌙';
    });

    // For add form
    const typeSelect = document.getElementById('type');
    if (typeSelect) {
        const priceGroup = document.getElementById('price-group');
        const conditionGroup = document.getElementById('condition-group');
        function toggleFields() {
            if (typeSelect.value === 'Sale') {
                priceGroup.style.display = 'block';
                conditionGroup.style.display = 'block';
            } else {
                priceGroup.style.display = 'none';
                conditionGroup.style.display = 'none';
            }
        }
        typeSelect.addEventListener('change', toggleFields);
        toggleFields();
    }

    // For search form
    const typeFilter = document.getElementById('type');
    if (typeFilter) {
        const priceRange = document.getElementById('price-range');
        function togglePriceRange() {
            if (typeFilter.value === 'Sale') {
                priceRange.style.display = 'block';
            } else {
                priceRange.style.display = 'none';
            }
        }
        typeFilter.addEventListener('change', togglePriceRange);
        togglePriceRange();
    }
});