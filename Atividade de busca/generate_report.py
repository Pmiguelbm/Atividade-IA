from __future__ import annotations

import datetime as _dt
import pathlib
import zipfile
from typing import Iterable, List

from graph_problem import INICIO, OBJETIVO, executar_todos


def _xml_escape(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def _document_xml(paragraphs: Iterable[str]) -> str:
    ps: List[str] = []
    for p in paragraphs:
        ps.append(
            "<w:p><w:r><w:t xml:space=\"preserve\">"
            + _xml_escape(p)
            + "</w:t></w:r></w:p>"
        )
    body = "".join(ps)
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<w:document "
        "xmlns:w=\"http://schemas.openxmlformats.org/wordprocessingml/2006/main\">"
        "<w:body>"
        + body
        + "<w:sectPr><w:pgSz w:w=\"11906\" w:h=\"16838\"/></w:sectPr>"
        + "</w:body></w:document>"
    )


def _styles_xml() -> str:
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<w:styles "
        "xmlns:w=\"http://schemas.openxmlformats.org/wordprocessingml/2006/main\">"
        "<w:style w:type=\"paragraph\" w:default=\"1\" w:styleId=\"Normal\">"
        "<w:name w:val=\"Normal\"/>"
        "</w:style>"
        "</w:styles>"
    )


def _content_types_xml() -> str:
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<Types xmlns=\"http://schemas.openxmlformats.org/package/2006/content-types\">"
        "<Default Extension=\"rels\" ContentType=\"application/vnd.openxmlformats-package.relationships+xml\"/>"
        "<Default Extension=\"xml\" ContentType=\"application/xml\"/>"
        "<Override PartName=\"/word/document.xml\" "
        "ContentType=\"application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml\"/>"
        "<Override PartName=\"/word/styles.xml\" "
        "ContentType=\"application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml\"/>"
        "</Types>"
    )


def _rels_xml() -> str:
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\">"
        "<Relationship Id=\"rId1\" "
        "Type=\"http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument\" "
        "Target=\"word/document.xml\"/>"
        "</Relationships>"
    )


def _document_rels_xml() -> str:
    return (
        "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"yes\"?>"
        "<Relationships xmlns=\"http://schemas.openxmlformats.org/package/2006/relationships\">"
        "<Relationship Id=\"rId1\" "
        "Type=\"http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles\" "
        "Target=\"styles.xml\"/>"
        "</Relationships>"
    )


def generate_docx(output_path: pathlib.Path) -> pathlib.Path:
    today = _dt.date.today().isoformat()
    runs = executar_todos(INICIO, OBJETIVO)

    paragraphs: List[str] = []
    paragraphs.append("RELATÓRIO TÉCNICO — Algoritmos de Busca em Grafos")
    paragraphs.append(f"Data: {today}")
    paragraphs.append("")
    paragraphs.append("1) Objetivo")
    paragraphs.append(
        "Implementar e aplicar os algoritmos: busca em largura (BFS), busca em profundidade (DFS), "
        "Dijkstra e A* em um problema de busca em grafo."
    )
    paragraphs.append("")
    paragraphs.append("2) Problema Modelado")
    paragraphs.append(
        f"O problema foi modelado como um grafo ponderado, em que cada nó representa um ponto do mapa (A..G). "
        f"O objetivo é encontrar um caminho de {INICIO} até {OBJETIVO}. "
        "As arestas possuem pesos representando custo/distância."
    )
    paragraphs.append("")
    paragraphs.append("3) Implementação")
    paragraphs.append("3.0) Como Executar")
    paragraphs.append("Executar demonstração: python run_demo.py")
    paragraphs.append("Executar apenas um algoritmo: python run_demo.py bfs|dfs|dijkstra|astar")
    paragraphs.append("Gerar este relatório: python generate_report.py")
    paragraphs.append("")
    paragraphs.append("3.1) Representação do Grafo")
    paragraphs.append(
        "O grafo foi representado como dicionário de adjacência (dict), em que cada nó aponta para seus vizinhos "
        "e respectivos pesos."
    )
    paragraphs.append("3.2) Algoritmos")
    paragraphs.append(
        "BFS: usa fila (FIFO) e encontra o menor número de arestas em grafos não ponderados."
    )
    paragraphs.append(
        "DFS: usa pilha (LIFO) e explora o máximo possível um ramo antes de retroceder."
    )
    paragraphs.append(
        "Dijkstra: usa fila de prioridade e encontra o menor custo acumulado em grafos com pesos não negativos."
    )
    paragraphs.append(
        "A*: usa fila de prioridade com f(n)=g(n)+h(n), combinando custo acumulado g(n) e heurística h(n). "
        "Neste trabalho, h(n) foi a distância euclidiana entre o nó e o objetivo, usando coordenadas 2D."
    )
    paragraphs.append("")
    paragraphs.append("4) Resultados")
    paragraphs.append(
        "Observação: BFS/DFS reportam custo como número de arestas do caminho encontrado. "
        "Dijkstra/A* reportam custo ponderado."
    )
    paragraphs.append("")

    for r in runs:
        path_str = " -> ".join(r.path) if r.path else "(sem solução)"
        paragraphs.append(r.name)
        paragraphs.append(f"  Caminho: {path_str}")
        paragraphs.append(f"  Custo: {r.cost}")
        paragraphs.append(f"  Ordem de visita: {', '.join(r.visited_order)}")
        paragraphs.append("")

    paragraphs.append("5) Conclusões")
    paragraphs.append(
        "BFS é adequada quando todas as arestas têm o mesmo custo (ou quando o objetivo é minimizar o número de passos). "
        "DFS pode encontrar soluções rapidamente, mas não garante o melhor caminho. "
        "Dijkstra garante otimalidade para pesos não negativos. "
        "A* tende a explorar menos nós que Dijkstra quando a heurística é admissível e informativa, mantendo otimalidade."
    )

    doc_xml = _document_xml(paragraphs)
    styles_xml = _styles_xml()

    output_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        zf_path = output_path
        zf = zipfile.ZipFile(zf_path, "w", compression=zipfile.ZIP_DEFLATED)
    except PermissionError:
        ts = _dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        zf_path = output_path.with_name(f"{output_path.stem}_{ts}{output_path.suffix}")
        zf = zipfile.ZipFile(zf_path, "w", compression=zipfile.ZIP_DEFLATED)

    with zf as z:
        z.writestr("[Content_Types].xml", _content_types_xml())
        z.writestr("_rels/.rels", _rels_xml())
        z.writestr("word/document.xml", doc_xml)
        z.writestr("word/styles.xml", styles_xml)
        z.writestr("word/_rels/document.xml.rels", _document_rels_xml())

    return zf_path


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    out = here / "relatorio_buscas.docx"
    path = generate_docx(out)
    print(str(path))


if __name__ == "__main__":
    main()
