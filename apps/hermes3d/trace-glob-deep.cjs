const Module = require("module");
const fs = require("fs");

const originalLoad = Module._load;
const originalReaddir = fs.readdir;

function printObject(label, value) {
  try {
    console.error(label, JSON.stringify(value, (key, val) => {
      if (typeof val === "function") return `[Function ${val.name || "anonymous"}]`;
      if (val instanceof RegExp) return String(val);
      return val;
    }, 2).slice(0, 12000));
  } catch (e) {
    console.error(label, String(value));
  }
}

function wrapMethod(owner, methodName, label) {
  if (!owner || typeof owner[methodName] !== "function") return;
  if (owner[methodName].__tourosTrace) return;

  const original = owner[methodName];

  function wrapped(...args) {
    console.error(`\n[TOUROS ${label}]`);
    console.error("METHOD:", methodName);
    console.error("ARGS:", args.slice(0, 3).map(x =>
      typeof x === "function" ? `[Function ${x.name}]` : x
    ));
    printObject("INSTANCE:", {
      cwd: this && this.cwd,
      root: this && this.root,
      pattern: this && this.pattern,
      options: this && this.options,
      cache: this && this.cache,
      symlinks: this && this.follow
    });
    console.error("CALLER STACK:\n", new Error(label).stack);
    return original.apply(this, args);
  }

  wrapped.__tourosTrace = true;
  owner[methodName] = wrapped;
}

function instrumentGlob(mod) {
  if (typeof mod !== "function") return mod;
  if (mod.__tourosDeepTrace) return mod;

  console.error("\n[TOUROS GLOB MODULE LOADED]");
  console.error("EXPORT KEYS:", Object.keys(mod));

  if (typeof mod.Glob === "function") {
    wrapMethod(mod.Glob.prototype, "_readdir", "GLOB ASYNC READDIR");
    wrapMethod(mod.Glob.prototype, "_readdirInGlobStar", "GLOB STAR READDIR");
  }

  if (typeof mod.GlobSync === "function") {
    wrapMethod(mod.GlobSync.prototype, "_readdir", "GLOB SYNC READDIR");
    wrapMethod(mod.GlobSync.prototype, "_readdirInGlobStar", "GLOB SYNC STAR READDIR");
  }

  const originalGlob = mod.glob;
  if (typeof originalGlob === "function" && !originalGlob.__tourosTrace) {
    function tracedGlob(...args) {
      console.error("\n[TOUROS GLOB FUNCTION]");
      console.error("PATTERN:", args[0]);
      printObject("OPTIONS:", args[1]);
      console.error("CALLER STACK:\n", new Error("glob function caller").stack);
      return originalGlob.apply(this, args);
    }
    tracedGlob.__tourosTrace = true;
    mod.glob = tracedGlob;
  }

  Object.defineProperty(mod, "__tourosDeepTrace", {
    value: true,
    configurable: true
  });

  return mod;
}

Module._load = function(request, parent, isMain) {
  const result = originalLoad.apply(this, arguments);

  if (
    request === "next/dist/compiled/glob" ||
    (typeof request === "string" && request.includes("next/dist/compiled/glob"))
  ) {
    return instrumentGlob(result);
  }

  return result;
};

fs.readdir = function(path, ...args) {
  const pathText = String(path);

  if (/Application Data|C:\\Users|C:\/Users/i.test(pathText)) {
    console.error("\n[TOUROS FS TARGET]");
    console.error("PATH:", pathText);
    console.error("CALLER STACK:\n", new Error("fs.readdir target").stack);
  }

  return originalReaddir.call(this, path, ...args);
};

console.error("[TOUROS DEEP TRACE READY]");
