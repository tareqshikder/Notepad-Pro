importScripts('https://cdn.jsdelivr.net/npm/marked@12.0.2/marked.min.js');
self.onmessage = (e) => {
    self.postMessage({ html: marked.parse(e.data.markdown) });
};
