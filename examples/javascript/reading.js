import * as z from "zod";

export const Reading = z.object({
  station: z.string().min(1).describe("Station code"),
  temp_c: z.number().min(-90).max(60).describe("Air temperature in Celsius"),
  status: z.enum(["ok", "suspect"]),
  note: z.string().optional(),
});
// In TypeScript, get the static type for free:
//   type Reading = z.infer<typeof Reading>;
