document.addEventListener("alpine:init", () => {
  Alpine.data("carousel", (count) => ({
    index: 0,
    count,
    timer: null,
    reduced: window.matchMedia("(prefers-reduced-motion: reduce)").matches,

    start() {
      if (this.reduced || this.count < 2 || this.timer) return;
      this.timer = setInterval(() => this.go(this.index + 1), 7000);
    },
    pause() {
      clearInterval(this.timer);
      this.timer = null;
    },
    go(i) {
      this.index = (i + this.count) % this.count;
      const track = this.$refs.track;
      track.scrollTo({
        left: this.index * track.clientWidth,
        behavior: this.reduced ? "auto" : "smooth",
      });
    },
  }));
});
