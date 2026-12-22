// The input is downmixed and resampled by Web Audio. Send batches of
// 16-bit mono samples to the page; never route microphone audio to speakers.
class InterviewPCM extends AudioWorkletProcessor {
  constructor() {
    super();
    this.samples = new Int16Array(1600);
    this.used = 0;
    this.port.onmessage = () => {
      this.flush();
      this.port.postMessage(null);
      this.done = true;
    };
  }
  flush() {
    if (this.used) {
      const block = this.samples.slice(0, this.used);
      this.port.postMessage(block, [block.buffer]);
      this.used = 0;
    }
  }
  process(inputs) {
    if (this.done) return false;
    const input = inputs[0][0];
    if (input) {
      for (const sample of input) {
        this.samples[this.used++] = Math.round(Math.max(-1, Math.min(1, sample)) * 32767);
        if (this.used === this.samples.length) this.flush();
      }
    }
    return true;
  }
}
registerProcessor("interview-pcm", InterviewPCM);
