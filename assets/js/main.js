function toggleMenu() {
    const nav = document.getElementById('mainNav');
    nav.classList.toggle('active');
}

document.addEventListener('DOMContentLoaded', function() {
    const serviceSearch = document.getElementById('serviceSearch');
    if (serviceSearch) {
        serviceSearch.addEventListener('keyup', function(e) {
            const searchTerm = e.target.value.toLowerCase();
            if (searchTerm.length > 2) {
                console.log('Searching for:', searchTerm);
            }
        });
    }

    document.addEventListener('click', function(event) {
        const nav = document.getElementById('mainNav');
        const toggle = document.querySelector('.mobile-menu-toggle');

        if (nav && toggle && nav.classList.contains('active') && !nav.contains(event.target) && !toggle.contains(event.target)) {
            nav.classList.remove('active');
        }
    });
});
