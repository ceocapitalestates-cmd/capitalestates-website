// GET /api/health → setup check (no personal data): token works, pipeline found, stage mapping, custom fields present.
import { handle, json, mortgagePipeline, mapStage, STEPS, customFieldMap } from "../lib/ghl.mjs";
export default handle(async () => {
  const p = await mortgagePipeline();
  const map = await customFieldMap();
  const want = ["loan type", "property address", "target close date", "client tasks", "referring agent email", "share status with agent", "last portal visit"];
  return json({
    ok: true, pipeline: p.name,
    stages: Object.values(p.stages).map((n) => ({ stage: n, clientStep: STEPS[mapStage(n).step], agentColumn: mapStage(n).column })),
    customFields: Object.fromEntries(want.map((w) => [w, !!(map["key:" + w] || map["name:" + w])]))
  });
});
export const config = { path: "/api/health" };
