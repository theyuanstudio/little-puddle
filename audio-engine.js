// Little Puddle — Warm Audio Engine
// Xylophone/marimba-style tones with harmonics and proper envelopes

(function() {
    let ctx = null;
    let audioEnabled = localStorage.getItem('ls-audio') !== 'off';
    let convolver = null; // reverb

    function getCtx() {
        if (!ctx) {
            ctx = new (window.AudioContext || window.webkitAudioContext)();
            buildReverb();
        }
        return ctx;
    }

    // Simple reverb impulse response
    function buildReverb() {
        const len = ctx.sampleRate * 0.6;
        const impulse = ctx.createBuffer(2, len, ctx.sampleRate);
        for (let ch = 0; ch < 2; ch++) {
            const data = impulse.getChannelData(ch);
            for (let i = 0; i < len; i++) {
                data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.5);
            }
        }
        convolver = ctx.createConvolver();
        convolver.buffer = impulse;
        convolver.connect(ctx.destination);
    }

    // Core: play a warm marimba/xylophone note
    function playNote(freq, duration, vol, opts) {
        if (!audioEnabled) return;
        const c = getCtx();
        const now = c.currentTime;
        const delay = (opts && opts.delay) || 0;
        const start = now + delay;
        const wet = (opts && opts.wet !== undefined) ? opts.wet : 0.15;

        // Fundamental
        const osc1 = c.createOscillator();
        osc1.type = 'sine';
        osc1.frequency.value = freq;

        // 2nd harmonic (octave) — gives brightness
        const osc2 = c.createOscillator();
        osc2.type = 'sine';
        osc2.frequency.value = freq * 2;

        // 3rd harmonic (subtle) — adds warmth
        const osc3 = c.createOscillator();
        osc3.type = 'sine';
        osc3.frequency.value = freq * 3;

        // Gain nodes
        const g1 = c.createGain();
        const g2 = c.createGain();
        const g3 = c.createGain();
        const master = c.createGain();

        osc1.connect(g1); g1.connect(master);
        osc2.connect(g2); g2.connect(master);
        osc3.connect(g3); g3.connect(master);

        // Dry path
        master.connect(c.destination);
        // Wet path (reverb)
        if (convolver && wet > 0) {
            const wetGain = c.createGain();
            wetGain.gain.value = wet;
            master.connect(wetGain);
            wetGain.connect(convolver);
        }

        // ADSR-ish envelope: fast attack, exponential decay
        const attack = 0.008;
        const peakVol = vol || 0.25;

        g1.gain.setValueAtTime(0, start);
        g1.gain.linearRampToValueAtTime(peakVol, start + attack);
        g1.gain.exponentialRampToValueAtTime(0.001, start + duration);

        g2.gain.setValueAtTime(0, start);
        g2.gain.linearRampToValueAtTime(peakVol * 0.3, start + attack);
        g2.gain.exponentialRampToValueAtTime(0.001, start + duration * 0.7);

        g3.gain.setValueAtTime(0, start);
        g3.gain.linearRampToValueAtTime(peakVol * 0.1, start + attack);
        g3.gain.exponentialRampToValueAtTime(0.001, start + duration * 0.5);

        osc1.start(start); osc1.stop(start + duration + 0.05);
        osc2.start(start); osc2.stop(start + duration + 0.05);
        osc3.start(start); osc3.stop(start + duration + 0.05);
    }

    // Pentatonic scale notes (Hz)
    const NOTES = {
        C4: 261.63, D4: 293.66, E4: 329.63, G4: 392.00, A4: 440.00,
        C5: 523.25, D5: 587.33, E5: 659.25, G5: 783.99, A5: 880.00,
        C6: 1046.50
    };

    // --- Sound Effects ---

    window.SproutAudio = {
        init: function() { getCtx(); },

        correct: function() {
            // Ascending major arpeggio — bright xylophone
            playNote(NOTES.C5, 0.35, 0.22, { delay: 0 });
            playNote(NOTES.E5, 0.35, 0.22, { delay: 0.1 });
            playNote(NOTES.G5, 0.5, 0.25, { delay: 0.2, wet: 0.25 });
        },

        wrong: function() {
            // Gentle descending — soft wood block feel
            playNote(220, 0.25, 0.12, { delay: 0, wet: 0.05 });
            playNote(185, 0.3, 0.10, { delay: 0.12, wet: 0.05 });
        },

        // Bouncy spring "boing boing" — 2nd wrong
        wrongFunny: function() {
            playNote(600, 0.08, 0.25, { delay: 0, wet: 0.05 });
            playNote(400, 0.08, 0.22, { delay: 0.08, wet: 0.05 });
            playNote(700, 0.08, 0.25, { delay: 0.16, wet: 0.05 });
            playNote(350, 0.08, 0.22, { delay: 0.24, wet: 0.05 });
            playNote(800, 0.1, 0.28, { delay: 0.32, wet: 0.1 });
            playNote(250, 0.3, 0.20, { delay: 0.42, wet: 0.15 });
        },

        // Slapstick "bonk bonk" — 3rd+ wrong
        wrongBonk: function() {
            playNote(180, 0.06, 0.30, { delay: 0, wet: 0 });
            playNote(800, 0.04, 0.15, { delay: 0.02, wet: 0 });
            playNote(160, 0.06, 0.28, { delay: 0.18, wet: 0 });
            playNote(750, 0.04, 0.13, { delay: 0.20, wet: 0 });
            playNote(140, 0.12, 0.25, { delay: 0.36, wet: 0.1 });
        },

        pop: function() {
            // Quick percussive tap
            playNote(NOTES.G5, 0.08, 0.12, { wet: 0 });
        },

        flip: function() {
            // Card flip — quick rising note
            playNote(NOTES.D5, 0.1, 0.10, { wet: 0 });
        },

        match: function() {
            // Two-note chime
            playNote(NOTES.E5, 0.4, 0.20, { delay: 0 });
            playNote(NOTES.A5, 0.5, 0.22, { delay: 0.12, wet: 0.2 });
        },

        strokeComplete: function() {
            // Single warm bell
            playNote(NOTES.A4, 0.4, 0.18, { wet: 0.2 });
        },

        levelUp: function() {
            // Celebration — full ascending scale with shimmer
            playNote(NOTES.C5, 0.3, 0.18, { delay: 0 });
            playNote(NOTES.E5, 0.3, 0.18, { delay: 0.1 });
            playNote(NOTES.G5, 0.3, 0.20, { delay: 0.2 });
            playNote(NOTES.C6, 0.6, 0.25, { delay: 0.3, wet: 0.35 });
        },

        win: function() {
            // Full victory fanfare
            playNote(NOTES.C5, 0.25, 0.18, { delay: 0 });
            playNote(NOTES.E5, 0.25, 0.18, { delay: 0.12 });
            playNote(NOTES.G5, 0.25, 0.20, { delay: 0.24 });
            playNote(NOTES.C6, 0.25, 0.22, { delay: 0.36 });
            // Chord shimmer
            playNote(NOTES.C5, 0.8, 0.12, { delay: 0.5, wet: 0.4 });
            playNote(NOTES.E5, 0.8, 0.12, { delay: 0.5, wet: 0.4 });
            playNote(NOTES.G5, 0.8, 0.14, { delay: 0.5, wet: 0.4 });
            playNote(NOTES.C6, 0.8, 0.14, { delay: 0.5, wet: 0.4 });
        },

        // Speech — uses pre-generated Azure Speech MP3s, falls back to browser TTS
        speak: function(text, lang) {
            if (!audioEnabled) return;
            var normLang = (lang === 'zh' || lang === 'zh-CN') ? 'zh' : 'en';
            var key = text.toLowerCase() + '|' + normLang;
            var file = window._SPEECH_FILES && window._SPEECH_FILES[key];
            if (file) {
                var audio = new Audio(file);
                audio.volume = 0.9;
                audio.play().catch(function() {});
                return;
            }
            // Fallback to browser speechSynthesis
            speechSynthesis.cancel();
            var u = new SpeechSynthesisUtterance(text);
            if (normLang === 'zh') {
                u.lang = 'zh-CN';
                u.rate = 0.75;
                u.pitch = 1.1;
            } else {
                u.lang = 'en-US';
                u.rate = 0.82;
                u.pitch = 1.05;
            }
            u.volume = 0.9;
            speechSynthesis.speak(u);
        },

        speakBoth: function(enText, cnText, delayMs) {
            if (!audioEnabled) return;
            this.speak(enText, 'en');
            setTimeout(() => this.speak(cnText, 'zh-CN'), delayMs || 700);
        },

        get enabled() { return audioEnabled; },
        set enabled(v) { audioEnabled = v; },

        toggle: function() {
            audioEnabled = !audioEnabled;
            localStorage.setItem('ls-audio', audioEnabled ? 'on' : 'off');
            return audioEnabled;
        },

        updateButton: function(btnId) {
            if (typeof PuddleUI !== 'undefined') { PuddleUI.updateAudioButton(btnId); return; }
            const b = document.getElementById(btnId || 'audio-toggle');
            if (b) {
                b.innerHTML = '<img src="assets/icons/speaker.png" alt="Audio" style="width:24px;height:24px;vertical-align:middle">';
                b.classList.toggle('off', !audioEnabled);
            }
        }
    };
})();
