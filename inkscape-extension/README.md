# Send to 3DPlotter.app

Free Inkscape extension to export clean SVGs for **[3DPlotter.app](https://3dplotter.app/)** — turn your Bambu Lab, Ender-3, Neptune 4, or Anycubic 3D printer into a pen plotter with raised-pen dry-run G-code.

## Supported Inkscape versions

Inkscape 1.2, 1.3, and 1.4 (Python 3.8+).

## Installation

1. Download the extension zip from [Releases](https://github.com/jannahuang123/3d-printer-pen-plotter-presets/releases), or clone [the repository](https://github.com/jannahuang123/3d-printer-pen-plotter-presets).
2. In Inkscape, open **Edit → Preferences → System** and open the **User extensions** folder.
3. Copy `send_to_3dplotter.inx` and `send_to_3dplotter.py` into that folder. If cloning, find them in `inkscape-extension/`.
4. Restart Inkscape.

## How to use

1. Select your paths, or leave nothing selected to export the full document.
2. Choose **Extensions → 3DPlotter → Send to 3DPlotter.app**.
3. Choose a printer preset and output folder if desired. The browser opens by default.
4. Drop the exported SVG into [3DPlotter.app](https://3dplotter.app/) to preview and export G-code.

The extension reports the full export path. With no output folder, it uses the Desktop, then the system temporary folder if necessary. It never overwrites an existing export or changes the open document. Opening the browser is optional. The extension makes no background network requests and does not upload the SVG.

## License

MIT. See [LICENSE](LICENSE).
