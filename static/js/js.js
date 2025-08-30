// وظائف شريط التنقل
document.addEventListener('DOMContentLoaded', function() {
    const menuButton = document.getElementById('menuButton');
    const menu = document.getElementById('menu');
    
    if (menuButton && menu) {
        menuButton.addEventListener('click', function() {
            menu.classList.toggle('active');
        });
    }
    
    // إغلاق القائمة عند النقر خارجها
    document.addEventListener('click', function(event) {
        if (menu && menuButton && menu.classList.contains('active')) {
            if (!menu.contains(event.target) && !menuButton.contains(event.target)) {
                menu.classList.remove('active');
            }
        }
    });
    
    // وظائف التمرير للأقسام
    document.querySelectorAll('.section-container').forEach(container => {
        const sections = container.querySelector('.sections');
        const prevBtn = container.querySelector('.prev-btn');
        const nextBtn = container.querySelector('.next-btn');
        
        if (sections && prevBtn && nextBtn) {
            const getCardScrollAmount = () => {
                const card = sections.querySelector('.book-card');
                if (!card) return 300;
                const cardWidth = card.offsetWidth;
                const gap = parseInt(window.getComputedStyle(sections).gap) || 0;
                return cardWidth + gap;
            };
            
            nextBtn.addEventListener('click', () => {
                sections.scrollBy({ left: -getCardScrollAmount(), behavior: 'smooth' });
            });
            
            prevBtn.addEventListener('click', () => {
                sections.scrollBy({ left: getCardScrollAmount(), behavior: 'smooth' });
            });
            
            // دعم السحب بالماوس + اللمس
            let isDown = false;
            let startX, scrollLeft;
            
            sections.addEventListener('mousedown', (e) => {
                isDown = true;
                startX = e.pageX;
                scrollLeft = sections.scrollLeft;
                sections.style.cursor = 'grabbing';
            });
            
            sections.addEventListener('mouseleave', () => { 
                isDown = false; 
                sections.style.cursor = 'grab'; 
            });
            
            sections.addEventListener('mouseup', () => { 
                isDown = false; 
                sections.style.cursor = 'grab'; 
            });
            
            sections.addEventListener('mousemove', (e) => {
                if (!isDown) return;
                const walk = (e.pageX - startX) * 2;
                sections.scrollLeft = scrollLeft - walk;
            });
            
            sections.addEventListener('touchstart', (e) => {
                startX = e.touches[0].pageX;
                scrollLeft = sections.scrollLeft;
            });
            
            sections.addEventListener('touchmove', (e) => {
                const x = e.touches[0].pageX;
                const walk = (x - startX) * 2;
                sections.scrollLeft = scrollLeft - walk;
            });
            
            sections.style.cursor = 'grab';
        }
    });
});