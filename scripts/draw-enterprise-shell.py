"""Editable SVG diagrams for Start with the Enterprise Shell.

Run from any directory. PNG siblings are rendered with rsvg-convert when available.
"""
from pathlib import Path
from html import escape
import shutil
import subprocess

OUT = Path(__file__).resolve().parents[1] / 'content/writing/start-with-the-enterprise-shell/images'
OUT.mkdir(parents=True, exist_ok=True)
INK = '#102c42'
MUTED = '#426071'
PAPER = '#f9f6ef'
BLUE = '#e8eef2'
BLUE_EDGE = '#678294'
AMBER = '#f2dfb9'
AMBER_EDGE = '#aa7626'


class Diagram:
    def __init__(self, width, height, title, desc):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            '<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto" markerUnits="strokeWidth"><path d="M0 0 L9 4.5 L0 9 Z" fill="#102c42"/></marker></defs>',
            f'<rect width="{width}" height="{height}" fill="{PAPER}"/>',
        ]

    def box(self, x, y, w, h, fill='white', stroke=INK, r=14):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')

    def text(self, x, y, value, size=28, bold=False, center=False, color=INK):
        self.parts.append(f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{"middle" if center else "start"}" fill="{color}">{escape(value)}</text>')

    def line(self, x1, y1, x2, y2, color=INK, dashed=False, arrow=False):
        self.parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3"' + (' stroke-dasharray="6 9"' if dashed else '') + (' marker-end="url(#arrow)"' if arrow else '') + '/>')

    def exchange(self, left, right, top=435, bottom=505):
        self.line(left, top, right, top, arrow=True)
        self.line(right, bottom, left, bottom, arrow=True)

    def save(self, name):
        path = OUT / f'{name}.svg'
        path.write_text('\n'.join(self.parts + ['</svg>']))
        renderer = shutil.which('rsvg-convert')
        if renderer:
            subprocess.run([renderer, str(path), '-o', str(path.with_suffix('.png'))], check=True)
        print(path)


def operating_model(managed):
    name = 'paas-operating-work' if managed else 'iaas-operating-work'
    title = 'PaaS: use a platform the provider operates' if managed else 'IaaS: our teams operate the guest systems'
    d = Diagram(1800, 1080, title, 'Illustrative application flow with forward and return arrows. Blue denotes provider-operated machinery; amber denotes the work retained by our teams.')
    d.text(60, 62, 'AGENTIC SYSTEMS, OUTSIDE IN', 24, True, color=MUTED)
    d.text(60, 125, title, 42, True)
    d.box(60, 165, 32, 27, AMBER, AMBER_EDGE, 4)
    d.text(107, 187, 'Your teams operate', 25)
    d.box(430, 165, 32, 27, BLUE, BLUE_EDGE, 4)
    d.text(477, 187, 'Provider operates', 25)
    d.text(60, 256, 'One illustrative deployment. Follow the request, then follow the operating work.', 28, color=MUTED)
    d.box(60, 375, 230, 180)
    d.text(175, 447, 'Client', 34, True, True)
    d.text(175, 490, 'Request / result', 24, center=True, color=MUTED)
    d.box(360, 375, 240, 180, BLUE, BLUE_EDGE)
    d.text(480, 430, 'Managed', 29, True, True)
    d.text(480, 469, 'application edge' if managed else 'load balancer', 26, True, True)
    d.text(480, 511, 'Routing · TLS', 24, center=True, color=MUTED)
    if managed:
        d.box(680, 310, 470, 310, BLUE, BLUE_EDGE)
        d.text(915, 357, 'Managed application hosting', 28, True, True)
        d.text(915, 399, 'Service compute & platform', 26, center=True, color=MUTED)
        d.box(710, 436, 410, 150, AMBER, AMBER_EDGE)
        d.text(915, 484, 'Your application', 29, True, True)
        d.text(915, 526, 'Code · Dependencies', 26, center=True)
        d.text(915, 564, 'Configuration · Health', 26, center=True)
        d.box(1240, 310, 490, 310, BLUE, BLUE_EDGE)
        d.text(1485, 357, 'Managed database', 30, True, True)
        d.text(1485, 399, 'Service engine & platform', 26, center=True, color=MUTED)
        d.box(1270, 436, 430, 150, AMBER, AMBER_EDGE)
        d.text(1485, 484, 'Your data & access', 29, True, True)
        d.text(1485, 526, 'Schema · Queries · Permissions', 25, center=True)
        d.text(1485, 564, 'Retention · Recovery settings', 25, center=True)
    else:
        d.box(680, 310, 470, 310, AMBER, AMBER_EDGE)
        d.text(915, 357, 'Application VM pool', 30, True, True)
        for x, label in [(710, 'VM 1'), (925, 'VM 2')]:
            d.box(x, 398, 195, 185, '#fffdf8', AMBER_EDGE)
            d.text(x+97, 440, label, 27, True, True)
            d.text(x+97, 483, 'Application', 24, center=True)
            d.text(x+97, 523, 'Runtime', 24, center=True)
            d.text(x+97, 563, 'Guest OS', 24, center=True)
        d.box(1240, 310, 490, 310, AMBER, AMBER_EDGE)
        d.text(1485, 357, 'Database on VMs', 30, True, True)
        d.text(1485, 427, 'Data · Schema · Queries', 28, center=True)
        d.text(1485, 476, 'Database engine', 28, center=True)
        d.text(1485, 525, 'Guest OS', 28, center=True)
        d.text(1485, 576, 'Replication / restore operated by team', 23, center=True, color=MUTED)
    for left, right in [(290, 360), (600, 680), (1150, 1240)]:
        d.exchange(left, right)
    for x, y in [(480, 555), (915, 620), (1485, 620)]:
        d.line(x, y, x, 690, BLUE_EDGE)
    d.box(360, 690, 1370, 130, BLUE, BLUE_EDGE)
    d.text(1045, 739, 'Provider infrastructure', 30, True, True)
    d.text(1045, 785, 'Physical compute · Storage · Physical networking · Virtualization', 28, center=True)
    d.box(60, 880, 1670, 145, AMBER, AMBER_EDGE)
    d.text(95, 926, 'WORK WE STILL OWN' if managed else 'OPERATING WORK OUR TEAMS MUST SUPPORT', 27, True)
    d.text(95, 969, 'Application releases · Identity & network configuration · Data correctness · Incident response', 27)
    d.text(95, 1006, 'Service settings · End-to-end recovery tests · Cost and capacity decisions' if managed else 'Guest OS & runtime patching · Database operations · Capacity · Backup and recovery tests', 27)
    d.save(name)


def workload():
    d = Diagram(2100, 1250, 'The enterprise shell', 'Shared enterprise capabilities above a horizontal request and response flow. Observability collects correlated execution evidence below. Execution and control internals are deferred.')
    d.text(60, 60, 'AGENTIC SYSTEMS, OUTSIDE IN', 26, True, color=MUTED)
    d.text(60, 120, 'The enterprise shell', 44, True)
    d.box(370, 165, 1670, 240, BLUE, BLUE_EDGE)
    d.text(410, 207, 'SHARED ENTERPRISE CAPABILITIES', 27, True, color=MUTED)
    for x, title, row1, row2 in [
        (410, 'Identity & access', 'People · Workload identities', 'Scoped service access'),
        (955, 'Hosting & delivery', 'Managed app platform · CI/CD', 'Configuration · Scaling'),
        (1500, 'Resilience & recovery', 'Backups · Restore / redeploy', 'Outstanding-work recovery'),
    ]:
        d.box(x, 235, 495, 135)
        d.text(x+247, 274, title, 29, True, True)
        d.text(x+247, 317, row1, 25, center=True, color=MUTED)
        d.text(x+247, 352, row2, 25, center=True, color=MUTED)
        d.line(x+247, 370, x+247, 448, BLUE_EDGE)
    d.line(410, 448, 1995, 448, BLUE_EDGE)
    d.line(410, 448, 410, 505, BLUE_EDGE)
    d.line(1995, 448, 1995, 505, BLUE_EDGE)
    d.text(1205, 486, 'Shared capabilities across the application', 26, center=True, color=MUTED)
    d.box(370, 505, 1670, 350, '#fffdf8', BLUE_EDGE)
    d.text(410, 547, 'APPLICATION & EXISTING BUSINESS INTERFACES', 25, True, color=MUTED)
    boxes = [
        (40, 270, ['Service rep', 'Existing portal'], ['Enterprise sign-in']),
        (410, 290, ['Traffic ingress'], ['TLS · Routing', 'Traffic limits']),
        (780, 330, ['Request access', '& validation'], ['Identity · Authorization', 'Request checks']),
        (1190, 390, ['Execution & control', 'system'], ['Carries request progress']),
        (1660, 335, ['Business APIs', 'Enterprise EDW / BI'], ['Operational interfaces', 'Curated analytical access']),
    ]
    for x, w, title, rows in boxes:
        d.box(x, 590, w, 205, AMBER if x == 1190 else 'white', AMBER_EDGE if x == 1190 else INK)
        for i, value in enumerate(title):
            d.text(x+w/2, 635+i*34, value, 28, True, True)
        start = 715 if len(title) == 2 else 690
        for i, value in enumerate(rows):
            d.text(x+w/2, start+i*34, value, 23, center=True, color=MUTED)
    for left, right in [(310, 410), (700, 780), (1110, 1190), (1580, 1660)]:
        d.exchange(left, right, 650, 755)
    d.text(358, 632, 'Request', 19, center=True)
    d.text(358, 783, 'Result', 19, center=True)
    for x in (555, 945, 1385, 1827):
        d.line(x, 795, x, 940, BLUE_EDGE, True)
    d.line(555, 940, 1827, 940, BLUE_EDGE, True)
    d.line(1205, 940, 1205, 1000, BLUE_EDGE, True)
    d.text(65, 895, 'Connected', 26, color=MUTED)
    d.text(65, 932, 'execution evidence', 26, color=MUTED)
    d.box(370, 1000, 1670, 195, BLUE, BLUE_EDGE)
    d.text(1205, 1046, 'OBSERVABILITY', 31, True, True)
    d.text(1205, 1091, 'OpenTelemetry → shared collection → existing investigation tools', 29, center=True)
    d.text(1205, 1133, 'Request & trace context · Versions · Dependencies · Timing · Outcomes', 28, center=True)
    d.text(1205, 1173, 'Later: evaluation findings linked to the same work', 25, center=True, color=MUTED)
    d.save('delivery-enterprise-shell')


def panel(d, x, y, w, h, title, rows, fill='white', size=27):
    d.box(x, y, w, h, fill, BLUE_EDGE if fill == BLUE else INK)
    d.text(x+w/2, y+43, title, size, True, True)
    for i, row in enumerate(rows):
        d.text(x+w/2, y+87+i*34, row, 24, center=True, color=MUTED)


def identity():
    d = Diagram(1900, 1180, 'Identity and authority across the application', 'Workload identity obtains resource-scoped tokens. Delegated user authority and autonomous application authority are distinct paths. Downstream services enforce authorization.')
    d.text(60, 60, 'AGENTIC SYSTEMS, OUTSIDE IN', 24, True, color=MUTED)
    d.text(60, 120, 'Identity and authority across the application', 42, True)
    panel(d, 490, 180, 770, 180, 'Enterprise identity & token service', ['Trusts the workload identity', 'Issues short-lived tokens for the target resource'], BLUE, 31)
    # Token request / response belongs to trusted execution code.
    d.line(700, 510, 700, 360, arrow=True)
    d.line(1040, 360, 1040, 510, arrow=True)
    d.text(565, 418, 'Workload proof', 23, center=True)
    d.text(565, 451, '+ delegation if used', 23, center=True)
    d.text(1170, 418, 'Target-resource', 23, center=True)
    d.text(1170, 451, 'access token', 23, center=True)
    panel(d, 60, 510, 330, 230, 'Signed-in caller', ['Token for this app', 'User authority'], 'white', 30)
    panel(d, 490, 510, 770, 230, 'Application execution / tool adapter', ['Dedicated workload identity from hosting platform', 'Acquires and attaches tokens outside model context', 'Probabilistic core receives no credentials'], AMBER, 31)
    panel(d, 1360, 510, 480, 230, 'Business / data API', ['Validate issuer, audience, expiry', 'Enforce operation + resource access', 'Apply tenant / row restrictions'], 'white', 30)
    d.exchange(390, 490, 580, 690)
    d.exchange(1260, 1360, 580, 690)
    d.text(1310, 557, 'Call', 22, center=True)
    d.text(1310, 721, 'Result', 22, center=True)
    panel(d, 60, 825, 860, 170, 'DELEGATED WORK', ['Act within the user’s permitted access', 'Obtain the downstream token through supported delegation'], BLUE, 29)
    panel(d, 980, 825, 860, 170, 'AUTONOMOUS WORK', ['Use explicit application grants for this job', 'No user session assumed; no shared integration identity'], BLUE, 29)
    d.text(60, 1060, 'IAM owns trust & lifecycle. Platform supplies workload identity. APIs enforce access.', 28, True)
    d.text(60, 1107, 'Long-running jobs reacquire valid authority and recheck access when execution resumes.', 27, color=MUTED)
    d.save('enterprise-identity')


def legacy_adapter():
    d = Diagram(1900, 1160, 'Contain the legacy identity at the adapter', 'Scoped callers reach a restricted adapter. Only that adapter may use the legacy credential for this integration. It enforces caller and operation access and records attribution before calling the legacy service.')
    d.text(60, 60, 'AGENTIC SYSTEMS, OUTSIDE IN', 24, True, color=MUTED)
    d.text(60, 120, 'Contain the legacy identity at the adapter', 42, True)
    d.box(600, 180, 1240, 650, BLUE, BLUE_EDGE)
    d.text(640, 227, 'CONSTRAINED LEGACY INTEGRATION', 27, True, color=MUTED)
    panel(d, 750, 270, 500, 150, 'Protected credential store', ['Read access: adapter identity only'], 'white', 29)
    d.line(850,540,850,420,arrow=True)
    d.text(702,475,'Adapter identity',23,center=True)
    d.line(1130,420,1130,540,arrow=True)
    d.text(1280,475,'Legacy credential',23,center=True)
    panel(d, 60, 540, 400, 220, 'Application / actor', ['Scoped token for adapter', 'Caller + execution context', 'No legacy credential or route'], 'white', 29)
    panel(d, 640, 540, 620, 220, 'Narrowly scoped adapter', ['Validate caller · Enforce resource access', 'Expose allowed operations only', 'Restricted permissions & network reach'], AMBER, 30)
    panel(d, 1450, 540, 340, 220, 'Legacy service', ['Fixed service account', 'Limited attribution', 'No original user identity'], 'white', 29)
    d.exchange(460,640,600,715)
    d.text(550,575,'Authorized call',21,center=True)
    d.text(550,745,'Result',23,center=True)
    d.exchange(1260,1450,600,715)
    d.text(1355,575,'Account-based call',20,center=True)
    d.text(1355,745,'Result',23,center=True)
    d.line(950,760,950,900,BLUE_EDGE,True,True)
    panel(d, 600, 900, 1240, 160, 'Adapter operation records → enterprise observability', ['Caller · Workload · Execution ID · Authorized operation · Resource · Outcome', 'Integration owner maintains the adapter, credential rotation and access restrictions'], 'white', 28)
    d.text(60,1110,'The adapter preserves attribution; the legacy service still sees its fixed account.',28,True)
    d.save('legacy-identity-adapter')


def data_path():
    d = Diagram(1900, 1420, 'Enterprise data: publish meaning, then expose access', 'Owned pipelines publish curated warehouse data and semantic models. Agent execution consumes an authorized read interface. Current operational state and business commands use a separate business API path.')
    d.text(60, 60, 'AGENTIC SYSTEMS, OUTSIDE IN', 24, True, color=MUTED)
    d.text(60, 120, 'Enterprise data: publish meaning, then expose access', 40, True)
    d.text(60, 200, 'DATA PUBLICATION  /  Data engineering & BI own this path', 26, True, color=MUTED)
    for x, w, title, rows in [
        (60, 340, 'Operational sources', ['Production records', 'Owned source systems']),
        (490, 340, 'Ingestion & transform', ['Batch / CDC / events', 'Quality · Replay · Lineage']),
        (920, 340, 'Curated EDW', ['Reconciled identities', 'Tested datasets · Freshness']),
        (1350, 490, 'Semantic / BI layer', ['Measures · Dimensions · Relationships', 'Supported analytical query surface']),
    ]:
        panel(d, x, 250, w, 190, title, rows, BLUE, 27)
    for left,right in [(400,490),(830,920),(1260,1350)]:
        d.line(left,340,right,340,arrow=True)
    d.text(60, 560, 'ANALYTICAL READS  /  Agent execution uses the supported interface', 26, True, color=MUTED)
    panel(d, 60, 610, 340, 210, 'Agent execution', ['Question / parameters', 'Caller or job authority'], AMBER, 28)
    panel(d, 600, 610, 660, 210, 'Authenticated read interface', ['Named operations or bounded semantic queries', 'Enforce access · Limit time, rows and query cost', 'Return structured results + source / freshness'], 'white', 29)
    d.exchange(400,600,675,775)
    d.text(500,651,'Query',23,center=True)
    d.text(500,805,'Result',23,center=True)
    # Queries rise to the semantic layer; results return on a separate route.
    d.line(1260,675,1450,675)
    d.line(1450,675,1450,440,arrow=True)
    d.line(1730,440,1730,775)
    d.line(1730,775,1260,775,arrow=True)
    d.text(1585,568,'Query',24,center=True)
    d.text(1585,730,'Analytical result',24,center=True)
    d.text(60, 920, 'OPERATIONAL WORK  /  Business service owners retain their transaction rules', 26, True, color=MUTED)
    panel(d, 60, 970, 340, 190, 'Agent execution', ['Current-state request', 'or business command'], AMBER, 28)
    panel(d, 600, 970, 660, 190, 'Business API', ['Authorize · Check current conditions', 'Perform supported operation · Return outcome'], 'white', 30)
    panel(d, 1450, 970, 390, 190, 'Owned records', ['Accessed by the service', 'Production transaction path'], BLUE, 29)
    d.exchange(400,600,1035,1115)
    d.exchange(1260,1450,1035,1115)
    d.text(60, 1250, 'No agent connection to production databases. No vector store assumed.', 30, True)
    d.text(60, 1300, 'Choose freshness, query freedom and operating cost deliberately; expose the data contract.', 27, color=MUTED)
    d.text(60, 1345, 'The same agent may use both paths. Analytical insight does not authorize or commit a transaction.', 26, color=MUTED)
    d.save('enterprise-data')


def observability():
    d = Diagram(1900, 1320, 'Observability: preserve the execution, then investigate it', 'Trace and job context connects application components. Dotted telemetry paths feed an OTLP collection gateway and investigation backend. Optional evaluation findings join by execution and trace identifiers.')
    d.text(60, 60, 'AGENTIC SYSTEMS, OUTSIDE IN', 24, True, color=MUTED)
    d.text(60, 120, 'Observability: preserve the execution, then investigate it', 39, True)
    d.text(60, 205, 'APPLICATION PATH  /  Trace context across calls; job identity across pauses and retries', 26, True, color=MUTED)
    for x,title,rows in [
        (60,'Application entry',['Request / execution ID','Service + release']),
        (540,'Actor steps',['Step · Attempt · Outcome','Trace / span context']),
        (1020,'Dependency calls',['Data · Tools · Models','Version · Duration · Outcome']),
        (1500,'Business APIs',['Operation · Outcome','Correlated service spans']),
    ]:
        panel(d,x,255,340,195,title,rows,'white',28)
        d.line(x+170,450,x+170,610,BLUE_EDGE,True)
    for left,right in [(400,540),(880,1020),(1360,1500)]:
        d.line(left,350,right,350,arrow=True)
    d.line(230,610,1670,610,BLUE_EDGE,True)
    d.line(730,610,730,760,BLUE_EDGE,True,True)
    d.text(70, 675, 'OTel instrumentation', 25, True, color=MUTED)
    d.text(70, 713, 'OTLP export', 24, color=MUTED)
    panel(d, 390, 760, 680, 260, 'Shared collection gateway', ['Receive → Filter / Enrich → Batch → Export', 'Configured sampling · Bounded retry / buffering', 'Capacity, dropped telemetry and health monitored'], BLUE, 31)
    panel(d, 1190, 760, 650, 260, 'Existing investigation backend', ['Store and query correlated execution evidence', 'Compare cohorts → Inspect traces → Test causes', 'Retention · Query access · Incident workflows'], BLUE, 31)
    d.line(1070,890,1190,890,arrow=True)
    d.text(1130,866,'Export',22,center=True)
    panel(d, 60, 1110, 1010, 160, 'Optional evaluation workers', ['Selected artifacts → findings with execution / trace ID and evaluator version', 'Asynchronous quality evidence; blocking checks belong in execution'], 'white', 28)
    d.line(1070,1190,1515,1190,BLUE_EDGE,True)
    d.line(1515,1190,1515,1020,BLUE_EDGE,True,True)
    d.text(1690,1095,'Linked findings',25,center=True,color=MUTED)
    d.save('enterprise-observability')


if __name__ == '__main__':
    operating_model(False)
    operating_model(True)
    workload()
    identity()
    legacy_adapter()
    data_path()
    observability()
