# Local tools and verification

Check versions on every run. Use the latest compatible stable tools from
official publishers. Compare installed versions with official releases and
security advisories. Check the actual capture tool and its runtime too.
Install only what is needed and permitted in a disposable environment. Keep
network requests limited to public package and advisory information; render
locally. Never change system packages, project manifests or lockfiles.

For the bundled helper, check [Python releases](https://www.python.org/downloads/),
[Pillow on PyPI](https://pypi.org/pypi/pillow/json) (`info.version`,
`info.requires_python`, yanked status and `vulnerabilities`), the selected
version's [JSON API](https://docs.pypi.org/api/json/) and
[Pillow advisories](https://github.com/python-pillow/Pillow/security/advisories).
Avoid affected operations and known unsafe versions. Never hardcode today's
latest version into the skill.

If latest stable is unavailable, try another verified local tool or the most
recent compatible safe release. Offline, use trusted local tools when the
same quality, privacy and checks are achievable; report unverified freshness.
If no safe equivalent can pass all checks, ask for the missing tool, access
or source. Never trade away fidelity to finish.

## Example

From a private scratch directory, set `HELPER` to the absolute path resolved
from [scripts/frame.py](../scripts/frame.py) and `VERSION` to the verified
stable Pillow release. Use an isolated [uv run](https://docs.astral.sh/uv/concepts/projects/run/)
or a temporary [venv](https://docs.python.org/3/library/venv.html) with the
same exact package installed from a trusted binary wheel. Example shell:

```sh
uv run --no-project --isolated --no-cache --no-build --with "pillow==$VERSION" \
  python "$HELPER" safe.png preview --style aurora
```

Use `--style all` for a requested demo. Supply a **new** output directory per
run. The helper accepts a single opaque 8-bit RGB/RGBA PNG in standard sRGB
without custom profiles or rotation, up to 32 megapixels. It exports a clean `source.png` and
one PNG per style. It does not detect secrets or approve images. Inspect first.
To check a last-resort mask, add `--mask X Y WIDTH HEIGHT` per rectangle in
native pixels measured from the top left. Use the private original as input
and only the verified `source.png` in comparisons. Never put secrets in paths.

If the helper is unavailable, use an equivalent local compositor: create an
opaque canvas with exterior padding, draw only outside the source bounds,
paste the safe raster without resampling, strip ancillary metadata while
preserving color, reopen, crop by the exact padding and compare decoded
channels with zero tolerance. Verify masks separately. Pixel comparison is
mandatory even if the agent has vision. See [Pillow Image](https://pillow.readthedocs.io/en/stable/reference/Image.html)
and [PNG options](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#png).
