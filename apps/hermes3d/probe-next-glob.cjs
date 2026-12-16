const path = require("path");
const modPath = require.resolve("next/dist/compiled/glob");
const mod = require(modPath);

console.log("MODULE_PATH:", modPath);
console.log("EXPORT_TYPE:", typeof mod);
console.log("EXPORT_KEYS:", Object.keys(mod || {}));

for (const key of Object.keys(mod || {})) {
  console.log("EXPORT_MEMBER:", key, typeof mod[key]);
}

console.log("DEFAULT_TYPE:", typeof (mod && mod.default));
console.log("GLOB_TYPE:", typeof (mod && mod.Glob));
