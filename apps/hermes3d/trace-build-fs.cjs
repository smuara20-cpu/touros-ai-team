const fs = require("node:fs");

function inspectPath(p, method) {
  let value = "";
  try {
    value = p instanceof URL ? p.pathname : String(p);
  } catch {}
  if (value.toLowerCase().includes("application data")) {
    console.error("\n[TOUROS FS TRACE] " + method + ": " + value);
    console.error(new Error("Filesystem caller stack").stack);
  }
}

for (const method of ["readdir", "readdirSync", "opendir", "opendirSync"]) {
  const original = fs[method];
  if (typeof original === "function") {
    fs[method] = function (p, ...args) {
      inspectPath(p, "fs." + method);
      return original.call(this, p, ...args);
    };
  }
}

for (const method of ["readdir", "opendir"]) {
  const original = fs.promises[method].bind(fs.promises);
  fs.promises[method] = function (p, ...args) {
    inspectPath(p, "fs.promises." + method);
    return original(p, ...args);
  };
}
