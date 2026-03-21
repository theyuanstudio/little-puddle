/**
 * PuddleCharacter — persistent companion mascot for Little Puddle games.
 * Floats to the right of the game area, just above the answers. Reacts to game events.
 * Shows streak fire badge when on a winning streak.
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
    let streakBadge = null;
    let reactTimer = null;
    let currentExpression = 'waving';
    let wrongCount = 0;
    let streakCount = 0;

    const ANIMATIONS = {
        bounce:  'pc-bounce 0.6s ease',
        shake:   'pc-shake 0.5s ease-in-out',
        wiggle:  'pc-wiggle 0.8s ease-in-out',
        pop:     'pc-pop 0.6s ease',
        spin:    'pc-spin 0.8s ease-in-out',
        float:   'pc-float 3s ease-in-out infinite',
    };

    // Streak milestones → character expressions
    const STREAK_LEVELS = [
        { min: 3,  expression: 'streak-warm',   label: '🔥' },
        { min: 5,  expression: 'streak-fire',    label: '🔥🔥' },
        { min: 10, expression: 'streak-blazing', label: '⚡' },
    ];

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
            @keyframes pc-enter{from{opacity:0;transform:scale(0.5)}to{opacity:1;transform:scale(1)}}
            @keyframes pc-streak-pop{0%{transform:scale(0.5);opacity:0}50%{transform:scale(1.3)}100%{transform:scale(1);opacity:1}}
            #puddle-character{
                position:absolute;top:-50px;left:50%;transform:translateX(-50%);
                display:flex;flex-direction:column;align-items:center;gap:0;
                pointer-events:none;
                animation:pc-enter 0.3s ease-out;
                z-index:50;
            }
            #puddle-character img{
                width:100px;height:100px;display:block;
                filter:drop-shadow(0 4px 12px rgba(110,197,255,0.25));
                animation:pc-float 3s ease-in-out infinite;
            }
            .pc-streak-badge{
                font-size:13px;font-weight:700;color:#f57f17;
                background:rgba(255,249,196,0.9);
                padding:2px 10px;border-radius:12px;
                box-shadow:0 2px 8px rgba(255,152,0,0.2);
                animation:pc-streak-pop 0.4s ease-out;
                white-space:nowrap;margin-top:-6px;
            }
            @media(max-width:480px){
                #puddle-character img{width:80px;height:80px}
                #puddle-character{top:-40px}
                .pc-streak-badge{font-size:11px;padding:2px 8px}
            }
        `;
        document.head.appendChild(style);

        el = document.createElement('div');
        el.id = 'puddle-character';
        img = document.createElement('img');
        img.alt = '';
        img.src = 'assets/character/waving.png';
        streakBadge = document.createElement('div');
        streakBadge.className = 'pc-streak-badge';
        streakBadge.style.display = 'none';
        el.appendChild(img);
        el.appendChild(streakBadge);
        // Insert at top of game container, positioned to overlap the edge
        const container = document.getElementById('game-container') || document.getElementById('game');
        if (container) {
            container.style.position = 'relative';
            container.appendChild(el);
        } else {
            document.body.appendChild(el);
        }
    }

    function updateStreakBadge() {
        if (!streakBadge) return;
        if (streakCount >= 3) {
            streakBadge.style.display = '';
            streakBadge.style.animation = 'none';
            void streakBadge.offsetWidth;
            streakBadge.style.animation = 'pc-streak-pop 0.4s ease-out';
            streakBadge.textContent = (streakCount >= 10 ? '⚡ ' : '🔥 ') + streakCount + ' streak!';
        } else {
            streakBadge.style.display = 'none';
        }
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
        streakCount = 0;
        updateStreakBadge();
        if (wrongCount === 1) show('oops', 'shake');
        else if (wrongCount === 2) show('oh-no', 'shake');
        else show('hmm', 'wiggle');
    }

    function correct() {
        wrongCount = 0;
        streakCount++;
        updateStreakBadge();
        if (streakCount >= 10) show('streak-blazing', 'spin');
        else if (streakCount >= 5) show('streak-fire', 'pop');
        else if (streakCount >= 3) show('streak-warm', 'bounce');
        else show('happy', 'bounce');
    }

    return { show, init, wrong, correct };
})();
