import { readFileSync } from "node:fs";
import { Reading } from "./reading.js";

const cases = JSON.parse(readFileSync(new URL("../cases.json", import.meta.url)));
const out = {};
for (const c of cases) {
  const r = Reading.safeParse(JSON.parse(c.json));
  out[c.name] = r.success ? r.data : null;
}
console.log(JSON.stringify({ Zod: out }));
