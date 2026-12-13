"""Editable architecture diagrams for What Retrieval Does This System Need?"""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('shell', ROOT / 'scripts/draw-enterprise-shell.py')
shell = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shell)
shell.OUT = ROOT / 'content/writing/what-retrieval-does-this-system-need/images'
shell.OUT.mkdir(parents=True, exist_ok=True)
INK, MUTED, BLUE, BLUE_EDGE, AMBER, AMBER_EDGE = (
    shell.INK, shell.MUTED, shell.BLUE, shell.BLUE_EDGE, shell.AMBER, shell.AMBER_EDGE)


def canvas(w, h, title, desc):
    d = shell.Diagram(w, h, title, desc)
    d.text(60, 55, 'AGENTIC SYSTEMS, OUTSIDE IN', 23, True, color=MUTED)
    d.text(60, 115, title, 40, True)
    return d


def panel(d, x, y, w, h, title, lines=(), fill='white'):
    d.box(x, y, w, h, fill, AMBER_EDGE if fill == AMBER else BLUE_EDGE)
    titles = title if isinstance(title, list) else [title]
    for i, line in enumerate(titles):
        d.text(x+w/2, y+43+34*i, line, 28, True, True)
    for i, line in enumerate(lines):
        d.text(x+w/2, y+60+34*len(titles)+33*i, line, 23, center=True, color=MUTED)


def paths():
    d = canvas(2050, 1420, 'Follow the information need to its owner',
               'The actor selects supported information interfaces and receives results. Current operational facts, analytical measures, known documents and document search remain distinct information paths. Shared access and observability apply across them.')
    panel(d, 60, 175, 1930, 130, 'Shared enterprise capabilities',
          ['Identity and scoped access · Supported interfaces · Delivery and recovery'], BLUE)
    panel(d, 60, 510, 490, 270, ['Actor and', 'context builder'],
          ['Identify the information needed', 'Call the appropriate interface', 'Combine the returned evidence'], AMBER)
    d.box(980, 330, 1010, 800, '#fffdf8', BLUE_EDGE)
    for y, title, lines in [
        (350, 'Business APIs', ['Current state · Available actions · Authoritative validation']),
        (550, 'EDW / BI query interface', ['Curated measures · Business definitions · Freshness']),
        (750, 'Authorized document read', ['Known document or bounded set · Full relevant context']),
        (950, 'Document retrieval', ['Search eligible material · Return passages and sources']),
    ]:
        panel(d, 1020, y, 930, 150, title, lines)
        d.line(760, y+45, 1020, y+45, arrow=True)
        d.line(1020, y+110, 840, y+110, arrow=True)
    d.line(550, 600, 760, 600)
    d.line(760, 395, 760, 995)
    d.line(840, 460, 840, 1060)
    d.line(840, 700, 550, 700, arrow=True)
    d.text(650, 565, 'Request', 24, center=True)
    d.text(650, 740, 'Information', 24, center=True)
    panel(d, 120, 920, 560, 170, 'Use the paths the task needs',
          ['One task may combine several sources.', 'No universal retrieval store is required.'], BLUE)
    for x, y in [(80, 780), (1485, 1130)]:
        d.line(x, y, x, 1190, BLUE_EDGE, dashed=True)
    d.line(80, 1190, 1485, 1190, BLUE_EDGE, dashed=True)
    d.line(1025, 1190, 1025, 1240, BLUE_EDGE, dashed=True, arrow=True)
    panel(d, 60, 1240, 1930, 130, 'Existing observability and evaluation',
          ['Task · Source and version · Access scope · Freshness · Timing · Evidence used · Outcome'], BLUE)
    d.save('information-paths')


def lifecycle():
    d = canvas(2100, 1400, 'Publish the agreement once per revision, read it across turns',
               'Source updates flow through extraction, transformation, validation and publication to a search store. Separately, the actor requests scoped evidence from the retrieval interface, which searches the store and returns passages. Both paths feed shared observability.')
    panel(d, 60, 175, 1980, 125, 'Shared enterprise identity, access and operating platform',
          ['Source owners establish meaning and freshness; application access is enforced throughout'], BLUE)
    d.text(60, 350, 'PREPARATION: SCHEDULED OR CHANGE-DRIVEN', 25, True)
    panel(d, 60, 390, 310, 190, 'Owned sources',
          ['Documents · Metadata', 'Versions · Permissions'])
    panel(d, 450, 390, 400, 190, ['Extract and', 'prepare passages'],
          ['Preserve structure and qualifiers'], AMBER)
    panel(d, 930, 390, 380, 190, ['Validate and', 'publish a revision'],
          ['Replace · Delete · Reconcile'], AMBER)
    panel(d, 1440, 390, 600, 190, 'Retrieval store and indexes',
          ['Text · Source/version · Applicability · Access', 'BM25 text index · Versioned section reads'], BLUE)
    for l, r in [(370, 450), (850, 930), (1310, 1440)]:
        d.line(l, 480, r, 480, arrow=True)
    d.text(60, 685, 'Updates include changed content, deletions and changed access.', 27)
    d.text(60, 730, 'Measure source-to-serving delay and verify the published representation.', 25, color=MUTED)

    d.text(60, 825, 'REQUEST PATH: RETURN EVIDENCE WITHIN THE TASK DEADLINE', 25, True)
    panel(d, 60, 870, 350, 200, ['Actor /', 'context builder'],
          ['Choose terms · Inspect hits', 'Refine query or read section'], AMBER)
    panel(d, 550, 870, 770, 200, 'Retrieval interface',
          ['Scope by caller, carrier and effective date',
           'Search returns ranked hits · Read opens a cited section'])
    d.exchange(410, 550, 920, 1010)
    d.text(480, 895, 'Search / read', 20, center=True)
    d.text(480, 1050, 'Evidence', 22, center=True)
    d.line(1320, 920, 1680, 920)
    d.line(1680, 920, 1680, 580, arrow=True)
    d.line(1770, 580, 1770, 1010)
    d.line(1770, 1010, 1320, 1010, arrow=True)
    d.text(1640, 785, 'Search', 24, center=True)
    d.text(1870, 785, 'Passages', 24, center=True)

    for x in [215, 650, 1120]:
        d.line(x, 580, x, 625, BLUE_EDGE, dashed=True)
    d.line(30, 625, 1120, 625, BLUE_EDGE, dashed=True)
    d.line(60, 970, 30, 970, BLUE_EDGE, dashed=True)
    d.line(30, 625, 30, 1190, BLUE_EDGE, dashed=True)
    d.line(2040, 480, 2070, 480, BLUE_EDGE, dashed=True)
    d.line(2070, 480, 2070, 1190, BLUE_EDGE, dashed=True)
    d.line(935, 1070, 935, 1190, BLUE_EDGE, dashed=True)
    d.line(30, 1190, 2070, 1190, BLUE_EDGE, dashed=True)
    d.line(1050, 1190, 1050, 1240, BLUE_EDGE, dashed=True, arrow=True)
    panel(d, 60, 1240, 1980, 130, 'Shared observability and evaluation',
          ['Source revision · Publication state · Index version · Retrieval stages · Returned evidence · Task outcome'], BLUE)
    d.save('preparation-and-retrieval')


def ownership():
    d = canvas(2100, 1270, 'Own the stages that need the team’s expertise',
               'Three deployment arrangements use the same preparation and search stages. Managed preparation and search delegates both; custom preparation with managed search retains domain transformations; team-operated search retains infrastructure work as well. Source meaning and quality remain owned.')
    panel(d, 60, 175, 1980, 150, 'Always owned by the enterprise and application teams',
          ['Source meaning · Supported questions · Access and freshness requirements · Evidence of useful results'], AMBER)
    columns = [
        (60, 'Managed retrieval path', BLUE, BLUE,
         ['Service ingestion and transformation', 'Configure sources; inspect output'],
         ['Service-operated indexing and query', 'Configure and evaluate retrieval'],
         ['Start here without an existing search platform.', 'Standard sources and supplied controls', 'must meet the application’s needs.']),
        (740, 'Custom preparation + managed search', AMBER, BLUE,
         ['Team-owned parsing and transformation', 'Publish passages with serving metadata'],
         ['Service-operated indexing and query', 'Preserve the prepared representation'],
         ['Choose when source structure needs custom work.', 'Retain the managed search capability', 'if its controls and quality are sufficient.']),
        (1420, 'Team-operated search platform', AMBER, AMBER,
         ['Existing or custom data pipeline', 'Team operates publication and recovery'],
         ['Team operates engine and indexes', 'Capacity · Upgrades · Relevance · Recovery'],
         ['Reuse a capable existing platform, or justify', 'new operating work through deployment', 'constraints or required search controls.']),
    ]
    for x, title, prep_fill, search_fill, prep_lines, search_lines, reason in columns:
        d.text(x+310, 390, title, 26, True, True)
        panel(d, x, 440, 620, 175, 'Prepare and publish', prep_lines, prep_fill)
        d.line(x+310, 615, x+310, 690, arrow=True)
        panel(d, x, 690, 620, 175, 'Index and retrieve', search_lines, search_fill)
        for i, line in enumerate(reason):
            d.text(x+310, 940+i*36, line, 24, center=True)
    d.box(60, 1105, 32, 27, BLUE, BLUE_EDGE, 4)
    d.text(110, 1128, 'Provider operates the stage', 24)
    d.box(740, 1105, 32, 27, AMBER, AMBER_EDGE, 4)
    d.text(790, 1128, 'Our teams operate the stage', 24)
    d.text(60, 1210, 'A custom parser does not require a self-hosted search engine.', 29, True)
    d.save('retrieval-operating-choices')


if __name__ == '__main__':
    paths()
    lifecycle()
    ownership()
