// Make sure the open After Effects project is saved to a file inside the project folder, so no build is lost.
// C = {file: "recreate.aep"}. If the open project already has a file, it is only reported, never replaced.
(function () {
    var C = __CFG__;
    var ROOT = __ROOT__, p = app.project, out = [];
    try {
        if (p.file) { out.push("open project: " + p.file.fsName); }
        else if (p.numItems === 0) { p.save(new File(ROOT + C.file)); out.push("created " + p.file.fsName); }
        else { out.push("UNSAVED project with " + p.numItems + " items: ask the user before saving it"); }
        try { p.timeDisplayType = TimeDisplayType.FRAMES; p.framesCountType = FramesCountType.FC_START_0; out.push("frames count from 0"); } catch (e1) { out.push("time display fail " + e1); }
        try { out.push("working space: " + (p.workingSpace || "None")); } catch (e2) {}
        out.push("write files allowed: " + (app.preferences.getPrefAsLong("Main Pref Section", "Pref_SCRIPTING_FILE_NETWORK_SECURITY") === 1));
    } catch (err) { out.push("ERROR " + err.toString()); }
    out.push("DONE");
    var f = new File(ROOT + "scripts/project_check.log"); f.encoding = "UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
})();
