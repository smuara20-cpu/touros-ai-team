const Module = require("module");
const originalLoad = Module._load;

Module._load = function(request, parent, isMain) {
  const loaded = originalLoad.apply(this, arguments);

  if (
    request === "next/dist/compiled/glob" &&
    typeof loaded === "function" &&
    !loaded.__tourosWrapped
  ) {
    function tracedGlob(pattern, options, callback) {
      const opts = options || {};
      console.error("\n[TOUROS GLOB CALL]");
      console.error("PATTERN:", pattern);
      console.error("OPTIONS:", JSON.stringify(opts, null, 2));
      console.error("CWD:", opts.cwd || "(not specified)");
      console.error("CALLER STACK:\n", new Error("Glob caller").stack);
      return loaded.apply(this, arguments);
    }

    Object.setPrototypeOf(tracedGlob, loaded);
    Object.assign(tracedGlob, loaded);
    tracedGlob.__tourosWrapped = true;

    return tracedGlob;
  }

  return loaded;
};
