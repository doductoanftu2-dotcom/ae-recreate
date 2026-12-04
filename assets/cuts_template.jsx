// Cut-rhythm timeline for footage-heavy videos: the reference video cut into one layer per shot.
// C = {comp, size, fps, F0, F1, footage: "source/x.mp4" (H.264), cuts: [[firstFrameOfShot, "note on the transition"]], check: [frames]}
// cuts[0][0] must equal F0. Layer names carry start frame and length; comp markers sit on every cut.
(function () {
    var C = __CFG__;
    var ROOT = __ROOT__, log = [], i;
    function pad4(n) { var s = String(n); while (s.length < 4) { s = "0" + s; } return s; }   // f0007, f0123, f10000: same names as the Python tools
    // Save only a project file that lives inside the project folder (one this skill created). Any other open project is the user's own: never save it for them.
    function saveOwn(pr) {
        if (!pr.file) { return "NOT SAVED: project has no file yet"; }
        if (pr.file.fsName.indexOf(new Folder(ROOT).fsName) !== 0) { return "NOT SAVED: " + pr.file.fsName + " is outside the project folder, so it is the user's own file. Ask the user to save it themselves."; }
        pr.save(); return "saved " + pr.file.fsName;
    }
    function L(s) { log.push(s); }
    function t(f) { return (f - C.F0) / C.fps; }
    try {
        app.beginUndoGroup("build cuts");
        var p = app.project, FOLDER = C.comp + " assets";
        for (i = p.numItems; i >= 1; i--) { var it = p.item(i); if ((it instanceof CompItem && it.name === C.comp) || (it instanceof FolderItem && it.name === FOLDER)) { it.remove(); } }
        var folder = p.items.addFolder(FOLDER);
        var foot = p.importFile(new ImportOptions(new File(ROOT + C.footage))); foot.parentFolder = folder;
        L("footage " + foot.width + "x" + foot.height + " " + foot.frameRate + "fps " + Math.round(foot.duration * foot.frameRate) + "f");
        var comp = p.items.addComp(C.comp, C.size[0], C.size[1], 1, (C.F1 - C.F0 + 1) / C.fps, C.fps);
        try { comp.displayStartFrame = C.F0; } catch (e0) {}
        var n = C.cuts.length, caps = [];
        for (i = 0; i < n; i++) {
            var a = C.cuts[i][0], b = (i + 1 < n) ? C.cuts[i + 1][0] : C.F1 + 1, len = b - a, note = C.cuts[i][1] || "";
            var ly = comp.layers.add(foot); ly.startTime = -C.F0 / C.fps; ly.inPoint = t(a); ly.outPoint = t(b);
            try { ly.audioEnabled = false; } catch (e2) {}
            ly.name = "SHOT " + ("0" + (i + 1)).slice(-2) + "  f" + a + "  " + len + "f";
            ly.label = len <= 6 ? 1 : (len <= 20 ? 2 : (len <= 40 ? 9 : 8)); ly.comment = note; ly.moveToEnd();
            var mv = new MarkerValue((i + 1) + ": " + len + "f"); mv.comment = note; comp.markerProperty.setValueAtTime(t(a), mv);
            caps.push([a, "SHOT " + (i + 1) + "/" + n + "   " + len + " frames   " + note]);
            L(ly.name + " in f" + Math.round(ly.inPoint * C.fps + C.F0) + " out f" + Math.round(ly.outPoint * C.fps + C.F0));
        }
        try { var au = comp.layers.add(foot); au.startTime = -C.F0 / C.fps; au.enabled = false; au.name = "AUDIO reference (video off)"; au.moveToEnd(); } catch (e3) { L("audio fail " + e3); }
        var tx = comp.layers.addText(caps[0][1]); tx.name = "NOTE shot info (hide before export)";
        var sp = tx.property("Source Text"), td = sp.value; td.resetCharStyle(); td.font = "ArialMT"; td.fontSize = Math.round(C.size[1] / 25); td.fillColor = [1, 1, 1]; td.applyFill = true; td.justification = ParagraphJustification.LEFT_JUSTIFY; sp.setValue(td);
        for (i = 0; i < caps.length; i++) { var d2 = sp.value; d2.text = caps[i][1]; sp.setValueAtTime(t(caps[i][0]), d2); }
        tx.property("Position").setValue([C.size[1] / 22, C.size[1] / 13]);
        try { var ds = tx.property("Effects").addProperty("ADBE Drop Shadow"); ds.property("Distance").setValue(1); ds.property("Softness").setValue(4); ds.property("Opacity").setValue(255); } catch (e5) {}
        tx.moveToBeginning(); tx.enabled = false;
        var CK = C.check || [];
        for (i = 0; i < CK.length; i++) { try { comp.saveFrameToPng(t(CK[i]), new File(ROOT + "check/ae_f" + pad4(CK[i]) + ".png")); } catch (e6) { L("png fail " + CK[i]); } }
        tx.enabled = true; comp.openInViewer(); app.endUndoGroup();
        try { L(saveOwn(p)); } catch (e8) { L("save fail " + e8); }
        L("layers " + comp.numLayers); L("DONE");
    } catch (err) { L("ERROR line " + err.line + ": " + err.toString()); try { app.endUndoGroup(); } catch (e9) {} }
    var f = new File(ROOT + "scripts/build_cuts.log"); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
})();
