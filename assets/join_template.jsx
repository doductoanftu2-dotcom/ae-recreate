// Join scene comps into one comp, add the reference video as an audio-only layer, save the project.
// C = {comp, size, fps, frames, scenes: [[compName, startFrame]], audio: "source/x.mp4" or null, check: [frames]}
(function () {
    var C = __CFG__;
    var ROOT = __ROOT__, FOLDER = C.comp + " assets", log = [], i, j;
    function pad4(n) { var s = String(n); while (s.length < 4) { s = "0" + s; } return s; }   // f0007, f0123, f10000: same names as the Python tools
    // Save only a project file that lives inside the project folder (one this skill created). Any other open project is the user's own: never save it for them.
    function saveOwn(pr) {
        if (!pr.file) { return "NOT SAVED: project has no file yet"; }
        if (pr.file.fsName.indexOf(new Folder(ROOT).fsName) !== 0) { return "NOT SAVED: " + pr.file.fsName + " is outside the project folder, so it is the user's own file. Ask the user to save it themselves."; }
        pr.save(); return "saved " + pr.file.fsName;
    }
    function L(s) { log.push(s); }
    try {
        app.beginUndoGroup("join scenes");
        var proj = app.project;
        for (i = proj.numItems; i >= 1; i--) { var it = proj.item(i); if ((it instanceof CompItem && it.name === C.comp) || (it instanceof FolderItem && it.name === FOLDER)) { it.remove(); } }
        var folder = proj.items.addFolder(FOLDER);
        var comp = proj.items.addComp(C.comp, C.size[0], C.size[1], 1, C.frames / C.fps, C.fps);
        for (i = 0; i < C.scenes.length; i++) {
            var src = null;
            for (j = 1; j <= proj.numItems; j++) { if (proj.item(j) instanceof CompItem && proj.item(j).name === C.scenes[i][0]) { src = proj.item(j); break; } }
            if (!src) { L("MISSING " + C.scenes[i][0]); continue; }
            var ly = comp.layers.add(src); ly.startTime = C.scenes[i][1] / C.fps;
            var end = (i + 1 < C.scenes.length ? C.scenes[i + 1][1] : C.frames) / C.fps;
            if (ly.outPoint > end) { ly.outPoint = end; }
            L(C.scenes[i][0] + " in f" + Math.round(ly.inPoint * C.fps) + " out f" + Math.round(ly.outPoint * C.fps));
        }
        if (C.audio) { try { var au = proj.importFile(new ImportOptions(new File(ROOT + C.audio))); au.parentFolder = folder; var al = comp.layers.add(au); al.name = "AUDIO reference (video off)"; al.enabled = false; al.moveToEnd(); } catch (ea) { L("audio fail " + ea); } }
        var CK = C.check || [];
        for (i = 0; i < CK.length; i++) { try { comp.saveFrameToPng(CK[i] / C.fps, new File(ROOT + "check/full_f" + pad4(CK[i]) + ".png")); } catch (e6) { L("png fail " + CK[i]); } }
        comp.openInViewer();
        app.endUndoGroup();
        L(saveOwn(proj));
        L("DONE");
    } catch (err) { L("ERROR line " + err.line + ": " + err.toString()); try { app.endUndoGroup(); } catch (e9) {} }
    var f = new File(ROOT + "scripts/build_join.log"); f.encoding = "UTF-8"; f.open("w"); f.write(log.join("\n")); f.close();
})();
