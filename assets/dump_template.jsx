// Write every keyframe of a comp to scripts/keys_<comp>.json so two comps can be compared (grading).
// C = {comp}. Frame numbers include the comp's displayStartFrame, so they match the SPEC.
(function () {
    var C = __CFG__;
    var ROOT = __ROOT__, p = app.project, out = [], src = null, rows = [], i;
    function q(s) { return '"' + String(s).replace(/\\/g, "\\\\").replace(/"/g, '\\"').replace(/[\r\n]+/g, " ") + '"'; }
    function val(v) {
        if (v === null || v === undefined) { return "null"; }
        if (typeof v === "number") { return String(Math.round(v * 100) / 100); }
        if (v instanceof Array) { var a = []; for (var k = 0; k < v.length; k++) { a.push(val(v[k])); } return "[" + a.join(",") + "]"; }
        if (v instanceof TextDocument) { return q(v.text); }
        if (v instanceof Shape) { return val(v.vertices); }
        return q(v);
    }
    function interp(x) { return x === KeyframeInterpolationType.HOLD ? "hold" : (x === KeyframeInterpolationType.LINEAR ? "linear" : "bezier"); }
    function walk(g, layer, path, c) {
        for (var k = 1; k <= g.numProperties; k++) {
            var pr = g.property(k), pp = path ? path + " > " + pr.name : pr.name;
            if (pr.propertyType === PropertyType.PROPERTY) {
                if (pr.numKeys > 0) {
                    var ks = [];
                    for (var n = 1; n <= pr.numKeys; n++) {
                        var e = "";
                        try { var ei = pr.keyInTemporalEase(n)[0], eo = pr.keyOutTemporalEase(n)[0]; e = ',"easeIn":[' + val(ei.speed) + "," + val(ei.influence) + '],"easeOut":[' + val(eo.speed) + "," + val(eo.influence) + "]"; } catch (e1) {}
                        ks.push('{"f":' + (Math.round(pr.keyTime(n) * c.frameRate) + c.displayStartFrame) + ',"v":' + val(pr.keyValue(n)) + ',"in":"' + interp(pr.keyInInterpolationType(n)) + '","out":"' + interp(pr.keyOutInterpolationType(n)) + '"' + e + "}");
                    }
                    rows.push('{"layer":' + q(layer) + ',"prop":' + q(pp) + ',"keys":[' + ks.join(",") + "]}");
                }
            } else { walk(pr, layer, pp, c); }
        }
    }
    try {
        for (i = 1; i <= p.numItems; i++) { if (p.item(i) instanceof CompItem && p.item(i).name === C.comp) { src = p.item(i); } }
        if (!src) { out.push("ERROR missing comp " + C.comp); } else {
            for (i = 1; i <= src.numLayers; i++) { walk(src.layer(i), src.layer(i).name, "", src); }
            var name = "keys_" + C.comp.replace(/[^A-Za-z0-9]+/g, "_") + ".json";
            var jf = new File(ROOT + "scripts/" + name); jf.encoding = "UTF-8"; jf.open("w"); jf.write('{"comp":' + q(C.comp) + ',"fps":' + src.frameRate + ',"rows":[\n' + rows.join(",\n") + "\n]}"); jf.close();
            out.push("wrote scripts/" + name + " with " + rows.length + " keyed properties");
        }
    } catch (err) { out.push("ERROR line " + err.line + ": " + err.toString()); }
    out.push("DONE");
    var f = new File(ROOT + "scripts/dump.log"); f.encoding = "UTF-8"; f.open("w"); f.write(out.join("\n")); f.close();
})();
