/*
 * LR CUTTING-EDGE 2025 - JAVASCRIPT
 * Kinetic Typography + Scroll Animations + 3D Tilt
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 CUTTING-EDGE 2025 Effekte aktiviert');
    
    // ========================================
    // 1. KINETIC TYPOGRAPHY (Auto-aktiviert durch CSS)
    // ========================================
    
    // Füge Klassen zu Texten für Staggered Animation
    const texts = document.querySelectorAll('.text');
    texts.forEach((text, index) => {
        text.style.animationDelay = `${0.2 + (index * 0.1)}s`;
    });
    
    console.log('✓ Kinetic Typography aktiviert');
    
    // ========================================
    // 2. SCROLL-TRIGGERED ANIMATIONS
    // ========================================
    
    // Intersection Observer für Scroll-Reveal
    const scrollObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('revealed');
                // Optional: Observer nach Reveal stoppen
                scrollObserver.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.15,
        rootMargin: '0px 0px -100px 0px'
    });
    
    // Füge scroll-reveal zu Content-Bereichen hinzu
    const contentLeft = document.querySelectorAll('.content-left');
    const contentRight = document.querySelectorAll('.content-right');
    const images = document.querySelectorAll('.main-image, .hero-image');
    
    contentLeft.forEach(el => {
        el.classList.add('scroll-slide-left');
        scrollObserver.observe(el);
    });
    
    contentRight.forEach(el => {
        el.classList.add('scroll-slide-right');
        scrollObserver.observe(el);
    });
    
    images.forEach(el => {
        el.classList.add('scroll-scale');
        scrollObserver.observe(el);
    });
    
    console.log('✓ Scroll-Triggered Animations aktiviert');
    
    // ========================================
    // 3. SUBTLE 3D TILT (1-2° nur!)
    // ========================================
    
    const slideContainer = document.querySelector('.slide-container');
    
    if (slideContainer) {
        slideContainer.classList.add('tilt-active');
        
        slideContainer.addEventListener('mousemove', (e) => {
            const rect = slideContainer.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            
            const centerX = rect.width / 2;
            const centerY = rect.height / 2;
            
            // NUR 1.5° max (sehr subtil!)
            const rotateX = ((y - centerY) / centerY) * -1.5;
            const rotateY = ((x - centerX) / centerX) * 1.5;
            
            slideContainer.style.transform = `perspective(2000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
        });
        
        slideContainer.addEventListener('mouseleave', () => {
            slideContainer.style.transform = 'perspective(2000px) rotateX(0deg) rotateY(0deg)';
        });
        
        console.log('✓ Subtle 3D Tilt aktiviert (max 1.5°)');
    }
    
    // ========================================
    // 4. STAGGERED ICON ANIMATIONS
    // ========================================
    
    const icons = document.querySelectorAll('.text i');
    icons.forEach((icon, index) => {
        icon.style.animationDelay = `${0.3 + (index * 0.1)}s`;
    });
    
    console.log('✓ Icon Pop-In Animation aktiviert');
    
    // ========================================
    // 5. ENHANCED PARALLAX (von vorher)
    // ========================================
    
    const watermark = document.querySelector('.watermark-logo');
    
    if (watermark) {
        document.addEventListener('mousemove', (e) => {
            const moveX = (e.clientX / window.innerWidth - 0.5) * 8;
            const moveY = (e.clientY / window.innerHeight - 0.5) * 8;
            
            watermark.style.transform = `translate(calc(-50% + ${moveX}px), calc(-50% + ${moveY}px))`;
        });
    }
    
    // ========================================
    // FINAL LOG
    // ========================================
    
    console.log('\n🎯 CUTTING-EDGE 2025 COMPLETE:');
    console.log('  1. ✅ Kinetic Typography (Text animiert sich)');
    console.log('  2. ✅ Scroll-Triggered Animations (Elemente fliegen rein)');
    console.log('  3. ✅ Subtle 3D Tilt (1.5° max, elegant)');
    console.log('  4. ✅ Icon Pop-In (Staggered)');
    console.log('  5. ✅ Enhanced Parallax (8px)');
    console.log('\n💎 Status: MODERNSTE DESIGN 2025!');
});
