---
name: cb-app-screenshots
description: Create polished, faithful screenshots and framed product images from real captures for READMEs, websites, listings and demos. Use when showing what a product actually looks like, replacing blurry screenshots or comparing presentation styles across terminal, web, desktop, mobile and other products.
license: MIT
compatibility: Requires local image processing and pixel comparison. The bundled helper uses Python and Pillow. Equivalent local tools are supported.
---

# Product screenshots

Help someone decide whether to install or try a product. Keep the product area at
native resolution and identical to the real capture, except for disclosed privacy
masks. Decorate only the surrounding canvas. Never generate, redraw, retype,
sharpen, upscale or rearrange the interface, even when source code is available.
This also applies to agents with image generation capabilities.

## 1. Establish the source

- Identify the target product, version, audience, destination and important
  states from the request and existing materials. Ask only for missing decisions
  that affect fidelity, access or publication. Work in the user's language.
- Accept user-supplied originals or capture the running product locally. Follow
  [capture and privacy](references/capture.md) and check [tool freshness](references/tooling.md)
  before processing. Use a private temporary directory outside the project.
  Keep captures local; never send them to online renderers or vision services.
- Record the source, version, theme, locale, viewport/device and scale when known.
  Distinguish supplied images from a build you verified. If an image conflicts
  with the target release, clarify or recapture. A pixel check cannot prove the
  origin of an image. Never present an unreleased feature as available.
- Check readability at 100%. For blur, clipping or insufficient detail, recapture
  at higher native resolution. If unavailable, request a better original for that
  view; continue independent views. Never reconstruct missing details.

## 2. Prepare and frame

1. Use realistic fictional records in the real product. If sensitive content
   remains, try another capture, then use an opaque mask only as a last resort.
   Complete privacy checks **before** showing even a comparison. Keep the raw
   source private. Use the safe original as the reference for all styles.
2. Run [the local helper](scripts/frame.py) as described in the tooling guide,
   or reproduce its checks with equivalent local tools. Keep all previews
   outside the destination. Default to **aurora** (teal, navy and indigo with
   a fine rim and shadow). Use a specific requested style when supplied.
   Never cover corners, introduce fake controls, or alter the product's colors.
3. If asked for a demo, alternatives or a style choice, show **exactly four**
   options on the same safe image: aurora, graphite, paper and dusk. Identify
   each outside the image. Wait for a choice before applying it to the set.
   Otherwise go straight to the comparison. A style choice alone is not
   approval to change files.

## 3. Verify, compare and wait

- Reopen each exported PNG. Verify dimensions and compare the entire inner
  rectangle against the safe reference at 1:1, including edges and alpha.
  Require zero differences. Verify masks separately against the private original.
  Reject extra metadata, animation, unintended transparency or color changes.
  On failure, fix the frame or recapture and repeat the checks.
- Inspect at native and intended display sizes, including mobile where relevant.
  Check clipping, contrast, readable labels, trustworthy context and consistent
  margins. Prefer a larger display width or a link to full size for dense text.
- Present each safe original beside its framed result, with full-size access,
  dimensions, verification results, masks and relevant limitations. Use local
  files or a local comparison page if inline images are unavailable. If you
  cannot inspect images locally, require human visual review; never claim it ran.
- **Stop for explicit approval of the exact set and destination.** Keep previews
  available for review. On feedback, revise and compare again. On a preview-only
  request, deliver previews and stop. Never replace originals, edit projects,
  commit, deploy or publish as a side effect of previewing.

## 4. Deliver approved files

Copy the exact approved PNGs only to authorized destinations. If previews were
lost or the pixels changed, repeat review. Preserve unrelated work. Check all
consumers, including cards, alt text, intrinsic dimensions, responsive layout and
tests. Keep presentation widths independent of native resolution. Compare copies
byte for byte and run the project's checks. Report paths, tool versions, freshness
or security limitations, tests, any manual checks left and cleanup. Delete only
your temporary raw data, environments and intermediates as soon as unneeded;
preserve requested deliverables. Leave application dependencies unchanged.
