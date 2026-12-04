// Duplicate a scene comp as "<comp> PRACTICE" and remove every keyframe in the copy, so the user can key it again.
// Values stay at what each property shows at the comp's last frame (the resting state). C = {comp}
(function () {
    var C = __CFG__;
    var ROOT = __ROOT__, p = app.project, out = [], src = null, n = 0, i;
    // Save only a project file that lives inside the project folder (one this skill created). Any other open project is the user's own: never save it for them.
    function saveOwn(pr) {
        if (!pr.file) { return "NOT SAVED: project has no file yet"; }
        if (pr.file.fsName.indexOf(new Folder(ROOT).fsName) !== 0) { return "NOT SAVED: " + pr.file.fsName + " is outside the project folder, so it is the user's own file. Ask the user to save it themselves."; }
        pr.save(); return "saved " + pr.file.fsName;
    }
    function strip(g, tEnd) {
        for (var k = 1; k <= g.numProperties; k++) {
            var pr = g.property(k);
            if (pr.propertyType === PropertyType.PROPERTY) {
                if (pr.numKeys > 0 && !pr.expressionEnabled) {
                    var v = null; try { v = pr.valueAtTime(tEnd, false); } catch (e0) {}
                    for (var q = pr.numKeys; q >= 1; q--) { pr.removeKey(q); n++; }
                    if (v !== null) { try { pr.setValue(v); } catch (e1) {} }
                }
            } else { strip(pr, tEnd); }
        }
    }
    try {
        app.beginUndoGroup("practice comp");
        var name = C.comp + " PRACTICE";
        for (i = p.numItems; i >= 1; i--) { var it = p.item(i); if (it instanceof CompItem) { if (it.name === name) { it.remove(); } else if (it.name === C.comp) { src = it; } } }
        if (!src) { out.push("ERROR missing comp " + C.comp); } else {
            var d = src.duplicate(); d.name = name;
            for (i = 1; i <= d.numLayers; i++) { strip(d.layer(i), d.duration - d.frameDuration); }
            d.openInViewer(); out.push("made " + name + ", removed " + n + " keyframes");
            out.push(saveOwn(p));
        }
        app.endUndoGroup();
    } catch (err) { out.push("ERROR line " + err.line + ": " + err.toString()); }
    out.push("DONE");
    var f = new File(ROOT + "scripts/practice.log"); f.encoding = "UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
})();
