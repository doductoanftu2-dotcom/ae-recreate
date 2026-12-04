// Export every frame in the given ranges from one comp, for frame-by-frame motion comparison (step 7).
// C = {comp, fps, F0 (first frame number of the comp, 0 for a joined comp), ranges: [[a, b]], dir: "check/motion/"}
// saveFrameToPng is asynchronous: after this script returns, wait until the file count stops growing.
(function () {
    var C = __CFG__;
    var ROOT = __ROOT__, p = app.project, c = null, n = 0, out = [];
    function pad4(n) { var s = String(n); while (s.length < 4) { s = "0" + s; } return s; }   // f0007, f0123, f10000: same names as the Python tools
    for (var i = 1; i <= p.numItems; i++) { if (p.item(i) instanceof CompItem && p.item(i).name === C.comp) { c = p.item(i); } }
    if (!c) { out.push("MISSING comp " + C.comp); } else {
        var d = new Folder(ROOT + C.dir); if (!d.exists) { d.create(); }
        for (var r = 0; r < C.ranges.length; r++) { for (var f = C.ranges[r][0]; f <= C.ranges[r][1]; f++) {
            try { c.saveFrameToPng((f - C.F0) / C.fps, new File(ROOT + C.dir + "ae_f" + pad4(f) + ".png")); n++; } catch (e) { out.push("fail " + f + " " + e); } } }
    }
    out.push("queued " + n); out.push("DONE");
    var f2 = new File(ROOT + "scripts/export_frames.log"); f2.encoding = "UTF-8"; f2.open("w"); f2.write(out.join("\n")); f2.close();
})();
