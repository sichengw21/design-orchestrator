# Assets and imagery

## Plan with the layout
For new design work, automatically create the visual assets the design needs, including original imagery. Carry this out within the approved scope. A preview uses an isolated copy. Do not modify a source project for a preview, generate during a read-only audit or publish anything through this step.

Inspect supplied material, existing brand assets, licenses, tokens, components and file conventions. Identify each visual's purpose, placement, aspect ratio, focal point, responsive crop, background and output format. Keep this inventory internal unless a handoff calls for it. Reuse approved material where accuracy or consistency requires it. Ask only for missing inputs that materially affect the result.

## Make the assets
- Marketing, editorial and portfolio pages: generate original hero and supporting imagery for image-led sections. For a new identity include a suitable mark, favicon or share image when in scope. Keep real client work, product imagery, identity and evidence accurate.
- Apps and dashboards: create functional assets such as icons, empty-state illustrations and onboarding graphics. Render real UI, charts and data with code. For a small control or text-only surface, use appropriate native assets and avoid decorative filler.
- For photography, artwork, textures, illustrations and transparent cutouts, load the installed `imagegen` skill and use the built-in image generation tool. Use the brief and layout to set subject, composition, lighting, palette, crop and negative space. Keep a consistent visual direction across the set. Inspect each result, fix obvious defects and reuse approved outputs. Keep essential text and controls in the interface.
- For logos, diagrams and icons, author editable SVG geometry or extend existing components. When using a generated concept, rebuild and inspect the vector at intended sizes. Never label an embedded bitmap as a vector. Use code for interactive graphics and include a static reduced-motion state.
- Coordinate with the lead skill. Use Hallmark for eligible layout work and the orchestrator's independent imagegen step for original imagery. Supply finished assets to the layout. Do not trigger Hallmark's separate Together API path or duplicate generations by default.
- Preserve authentic logos, screenshots, portraits and factual evidence. Never fabricate proof, endorsements or real product results. Label illustrative substitutes in previews and report missing originals. Avoid sending private material to outside services without authorization.

## Integrate and verify
Save selected files in the project or isolated preview using descriptive names. Preserve user originals. Embed assets in standalone HTML or package the dependencies with it. Track generated, supplied and licensed sources and any attribution obligations. Do not leave dependencies on generator caches, temporary URLs or remote hotlinks.

Use appropriate responsive sizes and compression, reserve dimensions and preserve transparency. Prioritize the hero and defer offscreen images as appropriate. Provide meaningful alt text for informative content and empty alt text or equivalent hiding for decoration. Check the rendered assets against the quality gate, including responsive crops, legibility and load failures. Report what was created, reused, missing and unverified.

If generation is unavailable, disclose the specific limitation and continue independent work with suitable supplied or native assets. Follow imagegen's explicit opt-in rule for CLI/API fallback. Do not silently use another paid provider. Report unresolved gaps before claiming readiness.
