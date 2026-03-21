// Shared utility functions for Little Puddle games
const PuddleUtils = {
    shuffle(a) { for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]} return a; },
    randInt(min, max) { return Math.floor(Math.random()*(max-min+1))+min; },
    pick(arr, n) { return PuddleUtils.shuffle([...arr]).slice(0, n); },
    // Track whether user has interacted with the game
    _hasPlayed: false,
    markPlayed() { PuddleUtils._hasPlayed = true; },
    confirmExit() {
        var s = document.getElementById('start-screen');
        // On start screen: always allow exit
        if (s && s.style.display !== 'none') { window.location.href = 'index.html'; return; }
        // Game started but no interaction yet: allow exit
        if (!PuddleUtils._hasPlayed) { window.location.href = 'index.html'; return; }
        // Has played: confirm
        if (confirm('Leave the game and go back to Little Puddle?')) window.location.href = 'index.html';
    },
};
