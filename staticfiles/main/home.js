// Navbar Dropdown: already handled by CSS :hover for desktop

// Banner slider: images scroll horizontally every 1.5 secs
document.addEventListener('DOMContentLoaded', () => {
    const slides = document.querySelectorAll('.slider-img');
    const wrapper = document.querySelector('.slider-wrapper');
    let idx = 0;
    if (!slides.length) return;
    setInterval(() => {
        idx = (idx + 1) % slides.length;
        wrapper.style.transform = `translateX(-${idx * (slides[0].offsetWidth + 18)}px)`;
    }, 1500);
});

// Theme change button: example toggle
document.querySelector('.theme-toggle')?.addEventListener('click', function() {
    document.body.classList.toggle('dark-theme');
});

// Cart example: no functionality, just UI
