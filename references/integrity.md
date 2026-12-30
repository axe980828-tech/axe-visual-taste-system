# Design Integrity Protocol (DIP)

Applicable before any edit, retouch, iteration, resize, upgrade, render, or implementation on an approved artifact.

1. Establish baseline: source version, frame size/aspect, artboard/viewpoint, content, arrangement, geometry, identity, color/material, lighting, interaction and export requirements. Mark unknowns rather than invent.
2. Partition variables with no overlap:
   - LOCK: explicit instructions, approved source features, unchanged-by-default properties outside requested scope.
   - CHANGE: user-authorized deltas stated in observable terms.
   - CONDITIONAL: incidental adjustments needed to achieve CHANGE; define criterion and ask first if they alter a lock or meaningful design/content.
   - UNKNOWN: unavailable source or unconfirmed property; disclose if relevant.
3. Use the least destructive mechanism: mask/select edit region, editable layers, nondestructive adjustment, targeted code diff, or new version. Don't flatten, crop, redraw, replace content, move elements, add objects, change camera, silhouette or navigation without authorization.
4. Compare before/after: exact canvas/aspect (or specified export scaling), content/text diff, bounding boxes/key landmarks/overlay, off-target pixels where appropriate, visual/semantic identity, geometry/negative spaces and functional behavior. For lighting edits compare incident effects separately from form. Specify tolerances per medium; exact lock means zero unapproved semantic/layout drift, not blindly pixel-identical under a light change.
5. Record each lock as PASS / FAIL / UNVERIFIED, with observation/test and relevant artifact. Fix FAIL, disclose UNVERIFIED, do not assert fidelity if the source or output can't be inspected. If tool cannot preserve critical geometry, offer mask-based/local alternative or request editable source.
6. Output unchanged properties, changed properties, method, verification, remaining drift. Preserve source and provide version/diff where practical.

Example: nightify a rendering, warm side-emitting LED; lock frame, camera, arrangement, hollow center and object's silhouette. Allow exposure/light reflections only. Buildings may receive richer secondary lighting without changing structure or stealing focal hierarchy. Exact 4K meaning depends on original aspect: clarify if export mandates a specific raster; don't stretch or crop by default.
