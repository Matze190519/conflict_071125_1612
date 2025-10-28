/*
 * LR TOP 5 EFFEKTE - JAVASCRIPT
 * Nur das Nötigste für Parallax
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('✨ TOP 5 Effekte aktiviert');
    
    // ========================================
    // SUBTLE PARALLAX (Wasserzeichen 5-10px)
    // ========================================
    const watermark = document.querySelector('.watermark-logo');
    
    if (watermark) {
        document.addEventListener('mousemove', (e) => {
            // Nur 8px Bewegung max (sehr subtil)
            const moveX = (e.clientX / window.innerWidth - 0.5) * 8;
            const moveY = (e.clientY / window.innerHeight - 0.5) * 8;
            
            watermark.style.transform = `translate(calc(-50% + ${moveX}px), calc(-50% + ${moveY}px))`;
        });
        
        console.log('✓ Subtle Parallax aktiviert (8px max)');
    }
    
    console.log('✓ Fade-In: 0.8s');
    console.log('✓ Hover Effects: 3-4px');
    console.log('✓ White Glow: Enhanced mit Puls (12s)');
    console.log('✓ Smooth Easing: Apple cubic-bezier');
});
