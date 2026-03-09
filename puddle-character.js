/**
 * PuddleCharacter — persistent companion mascot for Little Puddle games.
 * Sits in the bottom-right corner, gently floating. Reacts to game events.
 *
 * Usage:
 *   PuddleCharacter.show('happy', 'bounce')      // correct answer
 *   PuddleCharacter.wrong()                        // escalating wrong answer
 *   PuddleCharacter.correct()                      // correct answer (resets wrong count)
 *   PuddleCharacter.show('thinking', 'float')      // manual expression
 */
const PuddleCharacter = (() => {
    let el = null;
    let img = null;
    let reactTimer = null;
    let currentExpression = 'waving';
    let wrongCount = 0;

    const ANIMATIONS = {
        bounce:  'pc-bounce 0.6s ease',
        shake:   'pc-shake 0.5s ease-in-out',
        wiggle:  'pc-wiggle 0.8s ease-in-out',
        pop:     'pc-pop 0.6s ease',
        spin:    'pc-spin 0.8s ease-in-out',
        float:   'pc-float 3s ease-in-out infinite',
    };

    function init() {
        if (el) return;

        const style = document.createElement('style');
        style.textContent = `
            @keyframes pc-bounce{0%,100%{transform:translateY(0)}40%{transform:translateY(-24px)}60%{transform:translateY(-10px)}}
            @keyframes pc-shake{0%,100%{transform:translateX(0)}15%{transform:translateX(-6px)}30%{transform:translateX(6px)}45%{transform:translateX(-4px)}60%{transform:translateX(4px)}75%{transform:translateX(-2px)}}
            @keyframes pc-wiggle{0%,100%{transform:rotate(0)}20%{transform:rotate(-8deg)}40%{transform:rotate(8deg)}60%{transform:rotate(-5deg)}80%{transform:rotate(5deg)}}
            @keyframes pc-pop{0%{transform:scale(0)}50%{transform:scale(1.15)}75%{transform:scale(0.95)}100%{transform:scale(1)}}
            @keyframes pc-spin{0%{transform:rotate(0) scale(1)}50%{transform:rotate(360deg) scale(1.1)}100%{transform:rotate(360deg) scale(1)}}
            @keyframes pc-float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
            @keyframes pc-enter{from{opacity:0;transform:translateY(40px) scale(0.5)}to{opacity:1;transform:translateY(0) scale(1)}}
            #puddle-character{
                position:fixed;bottom:20px;left:50%;transform:translateX(-50%);z-index:150;
                pointer-events:none;
                animation:pc-enter 0.4s ease-out;
            }
            #puddle-character img{
                width:100px;height:100px;display:block;
                filter:drop-shadow(0 4px 12px rgba(110,197,255,0.25));
                animation:pc-float 3s ease-in-out infinite;
            }
            @media(max-width:480px){
                #puddle-character{bottom:12px}
            }
        `;
        document.head.appendChild(style);

        el = document.createElement('div');
        el.id = 'puddle-character';
        img = document.createElement('img');
        img.alt = '';
        img.src = 'assets/character/waving.png';
        el.appendChild(img);
        document.body.appendChild(el);
    }

    function show(expression, animation, duration) {
        init();
        duration = duration || 1400;

        if (reactTimer) { clearTimeout(reactTimer); reactTimer = null; }

        // Swap expression
        currentExpression = expression;
        img.src = 'assets/character/' + expression + '.png';

        // Play reaction animation (overrides idle float)
        img.style.animation = 'none';
        void img.offsetWidth; // force reflow
        img.style.animation = ANIMATIONS[animation] || '';

        // After reaction, return to idle float with current expression
        reactTimer = setTimeout(() => {
            img.style.animation = 'none';
            void img.offsetWidth;
            img.style.animation = ANIMATIONS.float;
            reactTimer = null;
        }, duration);
    }

    // Auto-init when the game starts (after start screen is dismissed)
    // Games can also call init() manually
    document.addEventListener('DOMContentLoaded', () => {
        // Delay init so it appears after the start screen
        const observer = new MutationObserver(() => {
            const startScreen = document.getElementById('start-screen');
            if (startScreen && startScreen.style.display === 'none') {
                init();
                observer.disconnect();
            }
        });
        observer.observe(document.body, { subtree: true, attributes: true, attributeFilter: ['style'] });
    });

    function wrong() {
        wrongCount++;
        if (wrongCount === 1) show('oops', 'shake');
        else if (wrongCount === 2) show('oh-no', 'shake');
        else show('hmm', 'wiggle');
    }

    function correct() {
        wrongCount = 0;
        show('happy', 'bounce');
    }

    return { show, init, wrong, correct };
})();
