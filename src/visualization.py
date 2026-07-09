import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pyvis.network import Network

try:
    from .config import CODEX_GRAPH_DIR
except ImportError:
    from config import CODEX_GRAPH_DIR


TYPE_COLORS = {
    "Paper": "#d9d9d9",
    "Page": "#f6bd60",
    "Section": "#f6bd60",
    "Equation": "#457b9d",
    "Model": "#457b9d",
    "Variable": "#8ecae6",
    "ProcessParameter": "#f4a261",
    "MaterialProperty": "#90be6d",
    "BoundaryCondition": "#b56576",
    "Assumption": "#b56576",
    "Phenomenon": "#6d597a",
    "PhysicalLaw": "#6d597a",
    "PerformanceMetric": "#2a9d8f",
    "Application": "#ffb703",
    "Evidence": "#adb5bd",
    "TreeGroup": "#eeeeee",
}


TYPE_SIZES = {
    "Paper": 36,
    "Section": 28,
    "Page": 22,
    "Equation": 24,
    "Model": 24,
    "TreeGroup": 18,
    "Evidence": 14,
}


DETAIL_PANEL_CSS = """
<style>
.graph-page { position: relative; }
.graph-detail-panel {
  position: fixed;
  top: 16px;
  right: 16px;
  width: min(420px, 34vw);
  max-height: calc(100vh - 32px);
  overflow-y: auto;
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid #d7d2c8;
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.18);
  border-radius: 14px;
  padding: 18px 18px 14px 18px;
  z-index: 9999;
  font-family: Georgia, "Times New Roman", serif;
}
.graph-detail-panel.hidden { display: none; }
.graph-detail-panel h2 { margin: 0 0 10px 0; font-size: 1.2rem; line-height: 1.3; }
.graph-detail-close {
  float: right;
  border: none;
  background: #efe8db;
  color: #433e36;
  border-radius: 999px;
  padding: 4px 10px;
  cursor: pointer;
}
.detail-card { font-size: 0.95rem; line-height: 1.45; }
.detail-section { margin-top: 10px; }
.detail-section h4 {
  margin: 0 0 4px 0;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: #6d655a;
}
.detail-section ul { margin: 0; padding-left: 18px; }
.equation-block {
  background: #f8f5ef;
  border: 1px solid #e6ded0;
  border-radius: 10px;
  padding: 10px;
  white-space: pre-wrap;
  word-break: break-word;
  overflow-x: auto;
}
.detail-empty { color: #6d655a; font-style: italic; }
</style>
"""


DETAIL_PANEL_HTML = """
<div id="graph-detail-panel" class="graph-detail-panel hidden">
  <button id="graph-detail-close" class="graph-detail-close" type="button">Close</button>
  <div id="graph-detail-content">
    <h2>Node Details</h2>
    <div class="detail-empty">Click an equation or model node to inspect its details.</div>
  </div>
</div>
"""


DETAIL_PANEL_SCRIPT = """
<script>
(function () {
  function renderMath(panel) {
    if (window.MathJax && window.MathJax.typesetPromise) {
      window.MathJax.typesetPromise([panel]).catch(function () {});
    }
  }
  function showNodeDetails(nodeData) {
    var panel = document.getElementById("graph-detail-panel");
    var content = document.getElementById("graph-detail-content");
    if (!panel || !content || !nodeData) {
      return;
    }
    var detailHtml = nodeData.detail_panel_html;
    if (!detailHtml) {
      detailHtml = "<div class='detail-card'><h2>" + (nodeData.label || nodeData.id || "Node Details") + "</h2></div>";
    }
    content.innerHTML = detailHtml;
    panel.classList.remove("hidden");
    renderMath(content);
  }
  function hideNodeDetails() {
    var panel = document.getElementById("graph-detail-panel");
    if (panel) {
      panel.classList.add("hidden");
    }
  }
  window.addEventListener("load", function () {
    var closeButton = document.getElementById("graph-detail-close");
    if (closeButton) {
      closeButton.addEventListener("click", hideNodeDetails);
    }
    if (typeof network === "undefined" || typeof nodes === "undefined") {
      return;
    }
    network.on("click", function (params) {
      if (!params.nodes || params.nodes.length === 0) {
        return;
      }
      showNodeDetails(nodes.get(params.nodes[0]));
    });
    network.on("deselectNode", hideNodeDetails);
  });
})();
</script>
"""


MATHJAX_SNIPPET = """
<script>
window.MathJax = {
  tex: {inlineMath: [['\\\\(', '\\\\)'], ['$', '$']]},
  svg: {fontCache: 'global'}
};
</script>
<script defer src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js"></script>
"""


def wrapped_label(label: str, width: int = 18) -> str:
    text = str(label)
    if len(text) <= width:
        return text
    words = text.split()
    if len(words) == 1:
        return "\n".join(text[i:i + width] for i in range(0, len(text), width))
    lines = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        if len(candidate) <= width:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    return "\n".join(lines)


def hierarchy_pos(G, root=None, width=1.0, vert_gap=0.2, vert_loc=0, xcenter=0.5):
    if root is None:
        roots = [n for n, d in G.in_degree() if d == 0]
        root = roots[0] if roots else list(G.nodes())[0]

    def _hierarchy_pos(G, root, left, right, vert_loc, pos, parent=None):
        children = list(G.successors(root))
        if not children:
            pos[root] = ((left + right) / 2, vert_loc)
            return pos

        dx = (right - left) / max(len(children), 1)
        next_left = left

        pos[root] = ((left + right) / 2, vert_loc)

        for child in children:
            next_right = next_left + dx
            pos = _hierarchy_pos(
                G,
                child,
                next_left,
                next_right,
                vert_loc - vert_gap,
                pos,
                root,
            )
            next_left = next_right

        return pos

    return _hierarchy_pos(G, root, 0, width, vert_loc, {})


def draw_static(G, name: str, tree: bool = False, output_dir=None):
    plt.figure(figsize=(22, 16))

    if tree:
        roots = [n for n, d in G.in_degree() if d == 0]
        pos = {}

        if len(roots) <= 1:
            pos = hierarchy_pos(G)
        else:
            offset = 0
            for root in roots:
                sub_nodes = nx.descendants(G, root) | {root}
                sub = G.subgraph(sub_nodes)
                sub_pos = hierarchy_pos(sub, root=root, xcenter=offset)
                for k, v in sub_pos.items():
                    pos[k] = (v[0] + offset, v[1])
                offset += 1.5
    else:
        pos = nx.spring_layout(G, seed=42, k=1.1)

    colors = [TYPE_COLORS.get(G.nodes[n].get("type", ""), "#cccccc") for n in G.nodes]
    sizes = [TYPE_SIZES.get(G.nodes[n].get("type", ""), 16) * 40 for n in G.nodes]

    labels = {node: wrapped_label(data.get("label", str(node)), width=18 if tree else 16) for node, data in G.nodes(data=True)}

    nx.draw_networkx_nodes(G, pos, node_size=sizes, node_color=colors, linewidths=0.8, edgecolors="#ffffff")
    nx.draw_networkx_edges(G, pos, arrows=True, alpha=0.45)
    nx.draw_networkx_labels(G, pos, labels=labels, font_size=6)

    if tree:
        edge_labels = {}
    else:
        edge_labels = nx.get_edge_attributes(G, "relation")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=5)

    plt.title(name.replace("_", " ").title())
    plt.axis("off")

    output_dir = output_dir or CODEX_GRAPH_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / f"{name}.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Saved static visualization: {out_path}")


def enhance_interactive_html(html: str) -> str:
    if "</head>" in html:
        html = html.replace("</head>", f"{MATHJAX_SNIPPET}{DETAIL_PANEL_CSS}</head>", 1)
    if "<body>" in html:
        html = html.replace("<body>", "<body><div class='graph-page'>", 1)
    if "</body>" in html:
        html = html.replace("</body>", f"{DETAIL_PANEL_HTML}{DETAIL_PANEL_SCRIPT}</div></body>", 1)
    return html


def draw_interactive(G, name: str, tree: bool = False, output_dir=None):
    net = Network(height="850px", width="100%", directed=True, cdn_resources="in_line")

    for node, data in G.nodes(data=True):
        node_type = data.get("type", "Unknown")
        node_kwargs = {
            "label": str(data.get("label", node)),
            "title": data.get("title", f"Display Label: {data.get('label', node)}<br>Internal ID: {node}<br>Type: {node_type}"),
            "color": TYPE_COLORS.get(node_type, "#cccccc"),
            "shape": "box" if tree and node_type in {"Paper", "Section", "Page", "Equation", "Model", "TreeGroup"} else "dot",
            "font": {"size": TYPE_SIZES.get(node_type, 16)},
            "detail_panel_html": data.get("detail_panel_html", ""),
            "internal_id": data.get("internal_id", node),
            "paper_id": data.get("paper_id", ""),
            "page": data.get("page", ""),
            "section_id": data.get("section_id", ""),
            "section_name": data.get("section_name", ""),
            "latex": data.get("latex", ""),
        }
        if tree:
            # Preserve the explicit Paper -> Section -> Page -> Equation -> Group -> Leaf order.
            node_kwargs["level"] = int(data.get("layer", 0))
            node_kwargs["physics"] = False
        net.add_node(node, **node_kwargs)

    for u, v, data in G.edges(data=True):
        net.add_edge(
            u,
            v,
            label=data.get("relation", ""),
            title=data.get("title") or data.get("evidence", ""),
        )

    if tree:
        net.set_options("""
        {"layout":{"hierarchical":{"enabled":true,"direction":"UD","sortMethod":"directed","shakeTowards":"roots","levelSeparation":170,"nodeSpacing":210,"treeSpacing":240,"blockShifting":false,"edgeMinimization":false,"parentCentralization":true}},
         "physics":{"enabled":false},
         "nodes":{"shape":"box","margin":10},
         "edges":{"smooth":{"enabled":true,"type":"cubicBezier","forceDirection":"vertical","roundness":0.28}}}
        """)
    else:
        net.repulsion(node_distance=180, spring_length=200)

    output_dir = output_dir or CODEX_GRAPH_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    out_path = output_dir / f"{name}.html"
    html = net.generate_html()
    html = enhance_interactive_html(html)
    out_path.write_text(html, encoding="utf-8", errors="ignore")

    print(f"Saved interactive visualization: {out_path}")


def visualize_graphs(flat_G, tree_G, output_dir=None):
    draw_static(flat_G, "flat_agentic_mkg", tree=False, output_dir=output_dir)
    draw_interactive(flat_G, "flat_agentic_mkg", output_dir=output_dir)

    draw_static(tree_G, "tree_agentic_mkg", tree=True, output_dir=output_dir)
    draw_interactive(tree_G, "tree_agentic_mkg", tree=True, output_dir=output_dir)
