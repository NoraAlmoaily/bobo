class SoundEngine {
  constructor() {
    this.ctx = null;
    this.enabled = true;
    document.addEventListener('click', () => {
      if (!this.ctx) this.ctx = new (window.AudioContext || window.webkitAudioContext)();
    }, { once: true });
  }

  _tone(freq, dur, type = 'sine', vol = 0.3, startTime = 0) {
    if (!this.ctx || !this.enabled) return;
    const now = this.ctx.currentTime + startTime;
    const osc = this.ctx.createOscillator();
    const gain = this.ctx.createGain();
    osc.connect(gain);
    gain.connect(this.ctx.destination);
    osc.type = type;
    osc.frequency.setValueAtTime(freq, now);
    gain.gain.setValueAtTime(vol, now);
    gain.gain.exponentialRampToValueAtTime(0.001, now + dur);
    osc.start(now);
    osc.stop(now + dur + 0.01);
  }

  click() { this._tone(600, 0.08, 'sine', 0.2); }

  correct() {
    this._tone(523, 0.12, 'sine', 0.35, 0);
    this._tone(659, 0.12, 'sine', 0.35, 0.1);
    this._tone(784, 0.2, 'sine', 0.35, 0.2);
  }

  wrong() {
    this._tone(200, 0.25, 'sawtooth', 0.4, 0);
    this._tone(150, 0.25, 'sawtooth', 0.3, 0.2);
  }

  tick() { this._tone(900, 0.04, 'square', 0.15); }
  urgentTick() { this._tone(1200, 0.06, 'square', 0.25); }

  reveal() {
    this._tone(440, 0.12, 'sine', 0.25, 0);
    this._tone(880, 0.15, 'sine', 0.2, 0.15);
  }

  start() {
    [261, 329, 392, 523].forEach((f, i) => this._tone(f, 0.15, 'sine', 0.3, i * 0.12));
  }

  win() {
    [523, 659, 784, 1047, 784, 1047, 1319].forEach((f, i) => this._tone(f, 0.15, 'sine', 0.35, i * 0.1));
  }

  gameOver() {
    [400, 300, 200].forEach((f, i) => this._tone(f, 0.2, 'sawtooth', 0.3, i * 0.2));
  }

  fanfare() {
    [523, 523, 659, 523, 784, 740].forEach((f, i) => this._tone(f, 0.18, 'sine', 0.4, i * 0.15));
  }
}

window.sfx = new SoundEngine();
