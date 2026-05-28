// app.js - Simplified version for mobile compatibility
import { EditorView, basicSetup } from "https://cdn.skypack.dev/codemirror";
import { EditorState } from "https://cdn.skypack.dev/@codemirror/state";
import { markdown } from "https://cdn.skypack.dev/@codemirror/lang-markdown";

class ProNotepad {
    constructor() {
        console.log("Notepad Initialized");
        this.mountEditor();
    }
    mountEditor() {
        const parent = document.getElementById('editor');
        this.view = new EditorView({
            state: EditorState.create({
                extensions: [basicSetup, markdown()]
            }),
            parent
        });
    }
    newTab() { alert("New Tab Clicked!"); }
    openFile() { alert("Open Clicked!"); }
}
window.notepad = new ProNotepad();

