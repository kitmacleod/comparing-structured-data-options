import * as z from "zod";
import { Reading } from "./reading.js";

console.log(Reading.parse({ station: "LHR", temp_c: 12.5, status: "ok" }));

const result = Reading.safeParse({ station: "LHR", temp_c: 999, status: "broken" });
if (!result.success) console.log(z.prettifyError(result.error));

console.log(z.toJSONSchema(Reading).properties.temp_c);
