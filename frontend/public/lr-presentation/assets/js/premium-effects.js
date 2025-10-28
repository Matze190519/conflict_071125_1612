// LR ULTRA PREMIUM EFFEKTE - JAVASCRIPT
// Alle 8 Effekte aktivieren

document.addEventListener('DOMContentLoaded', function() {
    
    // ========================================
    // 1. CURSOR TRAIL (Leuchtspur)
    // ========================================
    let cursorTrails = [];
    for (let i = 0; i < 20; i++) {
        let trail = document.createElement('div');
        trail.className = 'cursor-trail';
        document.body.appendChild(trail);
        cursorTrails.push(trail);
    }
    
    let mouseX = 0, mouseY = 0;
    let trailIndex = 0;
    
    document.addEventListener('mousemove', (e) => {
        mouseX = e.clientX;
        mouseY = e.clientY;
        
        let trail = cursorTrails[trailIndex];
        trail.style.left = mouseX + 'px';
        trail.style.top = mouseY + 'px';
        trail.style.opacity = '1';
        
        setTimeout(() => {
            trail.style.opacity = '0';
        }, 300);
        
        trailIndex = (trailIndex + 1) % cursorTrails.length;
    });
    
    // ========================================
    // 2. 3D TILT EFFEKT (Slides kippen bei Maus)
    // ========================================
    const slideContainer = document.querySelector('.slide-container');
    if (slideContainer) {
        slideContainer.addEventListener('mousemove', (e) => {
            const rect = slideContainer.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            
            const rotateX = (y - centerY) / 30;
            const rotateY = (centerX - x) / 30;
            
            slideContainer.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
        });
        
        slideContainer.addEventListener('mouseleave', () => {
            slideContainer.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg)';
        });
    }
    
    // ========================================
    // 3. RIPPLE EFFECT (Wasserwellen beim Klick)
    // ========================================
    document.querySelectorAll('.ripple').forEach(element => {
        element.addEventListener('click', function(e) {
            const ripple = document.createElement('span');
            ripple.className = 'ripple-effect';
            
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            
            this.appendChild(ripple);
            
            setTimeout(() => ripple.remove(), 600);
        });
    });
    
    // ========================================
    // 4. SCROLL-TRIGGERED ANIMATIONS
    // ========================================
    const observerOptions = {
        threshold: 0.2,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, observerOptions);
    
    document.querySelectorAll('.fade-in-up, .slide-in-left, .slide-in-right').forEach(el => {
        observer.observe(el);
    });
    
    // ========================================
    // 5. MAGNETIC CURSOR (Elemente ziehen Cursor an)
    // ========================================
    document.querySelectorAll('.magnetic').forEach(element => {
        element.addEventListener('mousemove', (e) => {
            const rect = element.getBoundingClientRect();
            const x = e.clientX - rect.left - rect.width / 2;
            const y = e.clientY - rect.top - rect.height / 2;
            
            element.style.transform = `translate(${x * 0.3}px, ${y * 0.3}px)`;
        });
        
        element.addEventListener('mouseleave', () => {
            element.style.transform = 'translate(0, 0)';
        });
    });
    
    // ========================================
    // 6. HOVER EFFEKT für Bilder
    // ========================================
    document.querySelectorAll('.main-image').forEach(img => {
        img.classList.add('image-hover-lift');
    });
    
});
