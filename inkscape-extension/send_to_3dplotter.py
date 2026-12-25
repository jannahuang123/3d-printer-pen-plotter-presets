"""Export an SVG copy for 3DPlotter.app without changing the open document."""

from copy import deepcopy
from datetime import datetime, timedelta
from pathlib import Path
import re
import tempfile
import webbrowser

import inkex
from lxml import etree


SVG = "http://www.w3.org/2000/svg"
INKSCAPE = "http://www.inkscape.org/namespaces/inkscape"
SODIPODI = "http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd"
PRINTERS = ("default", "bambu-a1", "ender-3", "neptune-4", "kobra")
BASE_URL = (
    "https://3dplotter.app/?utm_source=inkscape"
    "&utm_medium=extension&utm_campaign=send_to_3dplotter"
)
URL_REFERENCE = re.compile(r"""url\(\s*['"]?#([^\s)'"]+)['"]?\s*\)""")


def local_references(element):
    """Find local SVG references in attributes and style sheets."""
    for node in element.iter():
        if not isinstance(node.tag, str):
            continue
        for name, value in node.attrib.items():
            if etree.QName(name).localname == "href" and value.startswith("#"):
                yield value[1:]
            yield from URL_REFERENCE.findall(value)
        if node.tag == "{%s}style" % SVG and node.text:
            yield from URL_REFERENCE.findall(node.text)


def selection_copy(root, selected):
    """Copy selected subtrees with their ancestors, styles and definitions."""
    selected = set(selected)
    if root in selected:
        return deepcopy(root)
    ancestors = set()
    for node in selected:
        ancestors.update(node.iterancestors())

    def copy_branch(node):
        if node in selected:
            return deepcopy(node)
        if node not in ancestors:
            return None
        result = deepcopy(node)
        for child in list(result):
            result.remove(child)
        for child in node:
            branch = copy_branch(child)
            if branch is not None:
                result.append(branch)
        return result

    result = copy_branch(root)
    if result is None:
        return deepcopy(root)

    # Styles and definitions can affect any selected object.
    for index, child in enumerate(root):
        if child.tag in ("{%s}defs" % SVG, "{%s}style" % SVG):
            if child not in selected and child not in ancestors:
                result.insert(min(index, len(result)), deepcopy(child))

    # A selected clone may refer to an object outside the selection.
    original_ids = {
        node.get("id"): node for node in root.iter()
        if isinstance(node.tag, str) and node.get("id")
    }
    present = {
        node.get("id") for node in result.iter()
        if isinstance(node.tag, str) and node.get("id")
    }
    pending = list(local_references(result))
    defs = None
    while pending:
        reference = pending.pop()
        if reference in present or reference not in original_ids:
            continue
        dependency = deepcopy(original_ids[reference])
        if defs is None:
            defs = etree.Element("{%s}defs" % SVG)
            result.insert(0, defs)
        defs.append(dependency)
        present.update(
            node.get("id") for node in dependency.iter()
            if isinstance(node.tag, str) and node.get("id")
        )
        pending.extend(local_references(dependency))
    return result


def clean_copy(root, selected=None):
    """Remove editor-only data from the export copy only."""
    result = selection_copy(root, selected) if selected else deepcopy(root)
    for node in list(result.iter()):
        if not isinstance(node.tag, str):
            continue
        namespace = etree.QName(node).namespace
        if namespace in (INKSCAPE, SODIPODI) and node.getparent() is not None:
            node.getparent().remove(node)
            continue
        for name in list(node.attrib):
            if etree.QName(name).namespace in (INKSCAPE, SODIPODI):
                del node.attrib[name]
    return result


def save_svg(data, output_dir):
    """Write a new file, trying the requested folder, Desktop, then temp."""
    folders = []
    if output_dir:
        folders.append(Path(output_dir))
    folders.extend((Path.home() / "Desktop", Path(tempfile.gettempdir())))
    errors = []
    now = datetime.now()
    for folder in dict.fromkeys(folders):
        try:
            folder = folder.expanduser().resolve()
            if not folder.is_dir():
                continue
            # Exclusive creation prevents overwriting a previous export.
            for offset in range(1000):
                stamp = (now + timedelta(seconds=offset)).strftime("%Y%m%d_%H%M%S")
                path = folder / ("3dplotter_export_%s.svg" % stamp)
                try:
                    stream = path.open("xb")
                except FileExistsError:
                    continue
                try:
                    with stream:
                        stream.write(data)
                except OSError:
                    path.unlink(missing_ok=True)
                    raise
                return path
            errors.append("%s: too many filename collisions" % folder)
        except (OSError, RuntimeError) as exc:
            errors.append("%s: %s" % (folder, exc))
    raise OSError("Could not write SVG to an available folder. " + "; ".join(errors))


class SendTo3DPlotter(inkex.EffectExtension):
    def add_arguments(self, pars):
        pars.add_argument("--scope", default="selection", choices=("selection", "document"))
        pars.add_argument("--printer_preset", default="default", choices=PRINTERS)
        pars.add_argument("--open_browser", type=inkex.Boolean, default=True)
        pars.add_argument("--output_dir", default="")

    def effect(self):
        selected = list(self.svg.selection) if self.options.scope == "selection" else []
        root = clean_copy(self.svg, selected)
        data = etree.tostring(root, encoding="UTF-8", xml_declaration=True)
        try:
            path = save_svg(data, self.options.output_dir)
        except OSError as exc:
            raise inkex.AbortExtension("3DPlotter export failed: %s" % exc) from exc
        self.msg("SVG exported to: %s" % path)
        if self.options.open_browser:
            url = BASE_URL
            if self.options.printer_preset != "default":
                url += "&printer=" + self.options.printer_preset
            try:
                if not webbrowser.open(url):
                    self.msg("Could not open the browser. Visit %s" % url)
            except (OSError, webbrowser.Error) as exc:
                self.msg("Could not open the browser: %s. Visit %s" % (exc, url))


if __name__ == "__main__":
    SendTo3DPlotter().run()
