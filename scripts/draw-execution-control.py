"""Editable diagrams for Execution, Control and Continuity.

Uses the enterprise-shell drawing primitives to retain the series visual language.
Run with Python 3; rsvg-convert renders PNG siblings when installed.
"""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('shell', ROOT / 'scripts/draw-enterprise-shell.py')
shell = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shell)
shell.OUT = ROOT / 'content/writing/execution-control-and-continuity/images'
shell.OUT.mkdir(parents=True, exist_ok=True)
Diagram = shell.Diagram
INK, MUTED, BLUE, BLUE_EDGE, AMBER, AMBER_EDGE = (
    shell.INK, shell.MUTED, shell.BLUE, shell.BLUE_EDGE, shell.AMBER, shell.AMBER_EDGE)


def canvas(w, h, title, desc):
    d = Diagram(w, h, title, desc)
    d.text(55, 55, 'AGENTIC SYSTEMS, OUTSIDE IN', 23, True, color=MUTED)
    d.text(55, 115, title, 40, True)
    return d


def panel(d, x, y, w, h, title, lines=(), fill='white', size=27):
    d.box(x, y, w, h, fill, AMBER_EDGE if fill == AMBER else BLUE_EDGE if fill == BLUE else INK)
    titles = title if isinstance(title, list) else [title]
    for i, line in enumerate(titles):
        d.text(x+w/2, y+43+34*i, line, size, True, True)
    for i, line in enumerate(lines):
        d.text(x+w/2, y+52+34*len(titles)+33*i, line, 23, center=True, color=MUTED)


def framework():
    d = canvas(2100, 1170, 'Code frameworks and service-defined agents',
               'The code-framework path offers deployment to existing hosting or a compatible managed host. The service-defined path uses a provider execution engine. Hosting and framework are distinct choices.')
    d.box(60, 180, 1200, 490, '#fffdf8', BLUE_EDGE)
    d.text(95, 225, 'CODE WE DEPLOY', 28, True)
    panel(d, 95, 265, 1130, 150, 'Framework / loop library',
          ['Semantic Kernel · Microsoft Agent Framework · LangChain / LangGraph', 'Strands · Custom loop'], BLUE)
    panel(d, 95, 475, 510, 150, 'Application libraries',
          ['Business behavior · Context selection', 'Tool implementation · Coordination'], AMBER)
    panel(d, 715, 475, 510, 150, 'Invocation adapter',
          ['HTTP · Messages · Batch items', 'Packaging and host lifecycle'])
    d.line(360, 415, 360, 475, arrow=True)
    d.line(970, 475, 970, 415, arrow=True)
    d.line(660, 670, 660, 725)
    d.line(350, 725, 970, 725)
    for x in [350, 970]:
        d.line(x, 725, x, 795, arrow=True)
    panel(d, 60, 795, 580, 240, ['Existing application', 'hosting'],
          ['Service · Container · Function', 'Use the existing operating platform', 'Fit the host’s execution contract'], BLUE)
    panel(d, 680, 795, 580, 240, ['Compatible managed', 'agent host'],
          ['Provider operates the environment', 'Our code implements the loop', 'Example: AgentCore / Foundry hosting'], BLUE)
    d.box(1360, 180, 680, 855, '#fffdf8', BLUE_EDGE)
    d.text(1395, 225, 'AGENT DEFINED IN A SERVICE', 28, True)
    panel(d, 1400, 265, 600, 190, 'Provider-side agent definition',
          ['Instructions · Model · Tools', 'Example: Foundry prompt agent'], AMBER)
    d.line(1700, 455, 1700, 555, arrow=True)
    panel(d, 1400, 555, 600, 220, 'Provider execution engine',
          ['Service owns execution machinery', 'Customize through supported features', 'Client SDK invokes this service'], BLUE)
    d.text(1700, 870, 'The definition configures a service.', 27, True, True)
    d.text(1700, 920, 'It is not a locally executing agent SDK.', 25, center=True)
    d.text(60, 1110, 'All listed code frameworks can run independently of a managed agent host.', 30, True)
    d.save('framework-and-hosting')


def workflow():
    d = canvas(2000, 1300, 'One business workflow can cross several executions',
               'A business workflow can call synchronously, persist a wait and resume on a message. Its interpretation step contains a model/tool loop. Compensation is a defined business operation; no specific workflow engine is required.')
    d.text(60, 190, 'BASELINE: EXPLICIT BUSINESS COORDINATION', 27, True)
    for x, title, lines in [
        (60, 'Interpret request', ['Agent loop resolves intent', 'Return a structured decision']),
        (540, 'Commit step A', ['Invoke business operation', 'Record confirmed result']),
        (1020, 'Await event', ['Persist waiting state', 'End this execution']),
        (1500, 'Commit step B', ['Resume from recorded state', 'Complete or compensate']),
    ]:
        panel(d, x, 240, 400, 180, title, lines, AMBER if x == 60 else 'white')
    for left, right in [(460, 540), (940, 1020), (1420, 1500)]:
        d.line(left, 315, right, 315, arrow=True)
    panel(d, 1020, 540, 400, 150, 'Message / callback', ['Load workflow by identifier'], BLUE)
    d.line(1220, 540, 1220, 420, arrow=True)
    d.text(1260, 485, 'Resume', 24)
    panel(d, 1500, 540, 400, 150, 'Compensating step', ['Apply the defined business remedy'], BLUE, 26)
    d.line(1700, 420, 1700, 540, arrow=True)
    d.text(1740, 475, 'Failure requiring', 22)
    d.text(1740, 510, 'compensation', 22)
    d.text(60, 510, 'Calls can return immediately or resume on an event.', 27)
    d.text(60, 555, 'A waiting workflow does not require a live process.', 27)
    d.text(60, 630, 'Implementation: code + state + messaging,', 26, True)
    d.text(60, 670, 'a state-machine library, or a workflow engine.', 26, True)
    d.line(260, 420, 260, 460, BLUE_EDGE, dashed=True)
    d.line(260, 460, 30, 460, BLUE_EDGE, dashed=True)
    d.line(30, 460, 30, 800, BLUE_EDGE, dashed=True)
    d.line(30, 800, 60, 800, BLUE_EDGE, dashed=True, arrow=True)
    d.box(60, 760, 1840, 460, '#fffdf8', BLUE_EDGE)
    d.text(95, 810, 'INSIDE THE INTERPRETATION STEP: THE AGENT LOOP', 27, True)
    panel(d, 100, 875, 420, 160, 'Build context', ['State · History · Evidence'], AMBER)
    panel(d, 650, 875, 470, 160, 'Probabilistic core', ['Interpret / Propose a tool call'])
    panel(d, 1250, 875, 590, 160, 'Handle result', ['Execute tool and continue, or finish'])
    d.line(520, 950, 650, 950, arrow=True)
    d.line(1120, 950, 1250, 950, arrow=True)
    d.line(1545, 1035, 1545, 1120)
    d.line(1545, 1120, 310, 1120)
    d.line(310, 1120, 310, 1035, arrow=True)
    d.text(930, 1165, 'Tool result updates context; a final decision returns to the business workflow.', 26, center=True)
    d.save('loop-and-workflow')


def context():
    d = canvas(2100, 1190, 'State survives the actor that is using it',
               'Framework or runtime persistence connects actor execution to durable progress, conversation records and artifact storage. Structured state requires consistent updates; history and memory can share the same store. The design uses existing enterprise storage or managed persistence, without prescribing a database product.')
    panel(d, 60, 185, 1980, 205, 'Actor execution + framework / runtime persistence',
          ['Application defines business state and context selection',
           'Use supplied session serialization, checkpointing and restoration',
           'Load and save using conversation / workflow identity'], AMBER, 31)
    for x, title, lines in [
        (60, 'Execution and business progress', ['Current step · Pending actions · Outcomes',
              'Relational or document / key-value store', 'or managed checkpoint / workflow service',
              'Consistent updates · Stale-write protection']),
        (740, 'Conversation and retained memory', ['Ordered messages · Summaries · Scoped facts',
              'Can share the execution state store', 'or use managed history / memory storage',
              'Lookup by conversation / user / project']),
        (1420, 'Large artifacts', ['Files · Generated outputs · Supporting data',
               'Object storage', 'Version references retained in state',
               'Protect referenced versions during recovery']),
    ]:
        panel(d, x, 530, 620, 270, title, lines, BLUE, 26)
        center=x+310
        d.line(center-17, 390, center-17, 530, arrow=True)
        d.line(center+17, 530, center+17, 390, arrow=True)
    d.text(505, 505, 'Save / restore', 23, center=True)
    d.text(1185, 505, 'Append / retrieve', 23, center=True)
    d.text(1865, 505, 'Write / read', 23, center=True)
    panel(d, 60, 865, 960, 190, 'Existing enterprise storage services',
          ['Use framework-supported integrations',
           'Team configures access, retention and recovery',
           'Database / storage operation follows the shell'], BLUE)
    panel(d, 1080, 865, 960, 190, 'Managed persistence service',
          ['Use supplied session / checkpoint APIs',
           'Provider operates the backing storage',
           'Choose retention and recovery guarantees that fit'], BLUE)
    d.text(60, 1130, 'These are storage responsibilities. They can share a store; they do not require three new services.', 28, True)
    d.save('context-and-state')


def sessions():
    d = canvas(2200, 1170, 'Act, persist and release',
               'The entry transaction saves a turn before inline or queued dispatch. A worker claims ownership, restores a checkpoint and runs the loop. Checkpoints and outcomes are saved throughout execution. Completion or a durable wait releases ownership; the result returns to the caller. A later turn can use any worker.')
    panel(d, 420, 190, 1720, 220, 'Framework / platform persistence + linked business records',
          ['Supplied checkpoints · Conversation history · Application operation outcomes',
           'Configure durable backends and retention; use the provided save / restore APIs',
           'Reuse platform dispatch and concurrency control before adding custom machinery'], BLUE, 31)
    panel(d, 40, 600, 280, 270, 'Caller',
          ['Conversation ID', 'Request ID', 'New turn / callback'])
    panel(d, 420, 600, 370, 270, '1. Accept',
          ['Server run API or existing jobs', 'Apply request identity', 'Use supplied dispatch'])
    panel(d, 990, 600, 550, 270, ['2. Claim and restore', '3. Act and checkpoint'],
          ['Framework restores / checkpoints', 'Application supplies tools / behavior', 'Platform coordinates active work'], AMBER)
    panel(d, 1700, 600, 440, 270, '4. Release',
          ['Save at supported boundaries', 'Return result / waiting status', 'Host manages idle compute'])
    for left, right in [(320, 420), (790, 990), (1540, 1700)]:
        d.line(left, 725, right, 725, arrow=True)
    d.text(890, 770, 'Inline or', 23, center=True)
    d.text(890, 803, 'durable queue', 23, center=True)
    for x, label in [(605, 'Accept / resume'), (1265, 'Load / checkpoint'), (1920, 'Save / return')]:
        d.line(x-18, 410, x-18, 600, arrow=True)
        d.line(x+18, 600, x+18, 410, arrow=True)
        d.text(x+52, 490, label, 22)
    d.line(1920, 870, 1920, 985)
    d.line(1920, 985, 180, 985)
    d.line(180, 985, 180, 870, arrow=True)
    d.text(1100, 1030, 'Saved response or status returns to the caller; later turns can run on another worker.', 27, center=True)
    d.text(60, 1110, 'Map these responsibilities to supplied capabilities. Add leases, outboxes or schedulers only for uncovered gaps.', 28, True)
    d.save('session-continuity')


def recovery():
    d = canvas(2100, 1150, 'Recovery follows the owner of each persistence service',
               'For team-operated storage, configure backup or replication on the supported backend. For managed persistence, use the provider recovery contract and supported restore or export mechanisms. Both paths must support resumption and reconciliation of external effects.')
    d.box(60, 185, 950, 520, '#fffdf8', BLUE_EDGE)
    d.text(95, 235, 'WE OPERATE THE BACKEND', 28, True)
    panel(d, 100, 280, 870, 180, 'Framework backend + application stores',
          ['Configure HA, backups and artifact protection',
           'Start with one active region and an off-region restore path'], BLUE)
    d.line(535, 460, 535, 510, arrow=True)
    panel(d, 100, 510, 870, 150, 'Restore / promote through supported mechanisms',
          ['Add a replicated standby when restore misses the target'], BLUE)
    d.box(1090, 185, 950, 520, '#fffdf8', BLUE_EDGE)
    d.text(1125, 235, 'PROVIDER OPERATES THE STORE', 28, True)
    panel(d, 1130, 280, 870, 180, 'Managed session / checkpoint / memory service',
          ['Verify retention, recovery guarantees and region scope',
           'Use documented restore / export options'], BLUE)
    d.line(1565, 460, 1565, 510, arrow=True)
    panel(d, 1130, 510, 870, 150, 'Recovery contract must meet the application need',
          ['An unmet requirement changes the service or backend choice'], AMBER)
    d.line(535, 705, 535, 765)
    d.line(1565, 705, 1565, 765)
    d.line(535, 765, 1565, 765)
    d.line(1050, 765, 1050, 825, arrow=True)
    panel(d, 220, 825, 1660, 175, 'Resume through the framework / platform; reconcile business effects',
          ['Confirm referenced artifacts survived and isolate old execution before failover',
           'A restored checkpoint does not prove whether a downstream action completed'], AMBER, 29)
    d.text(60, 1080, 'Use supplied recovery machinery. Test the end-to-end result against the business recovery target.', 28, True)
    d.save('state-recovery')


def tools():
    d = canvas(1900, 1140, 'Preserve the operation across an uncertain response',
               'Persist intent and an operation identifier before dispatch. Confirmed outcomes become progress. A timeout enters reconciliation, where status lookup or an idempotent retry can establish the outcome. Otherwise work remains explicitly unresolved.')
    panel(d, 60, 220, 460, 230, 'Record intent durably',
          ['Stable operation ID + fixed arguments', 'Accepted action · Current progress', 'Before dispatch'], AMBER)
    panel(d, 650, 220, 500, 230, 'Invoke business operation',
          ['Validate arguments and authority', 'Pass the same operation ID', 'Apply deadline and retry contract'])
    panel(d, 1280, 220, 560, 230, 'Owning business service',
          ['Validate current business conditions', 'Apply the operation', 'Return outcome / operation status'], BLUE)
    d.line(520, 320, 650, 320, arrow=True)
    d.line(1150, 295, 1280, 295, arrow=True)
    d.line(1280, 390, 1150, 390, arrow=True)
    d.text(1215, 435, 'Response', 21, center=True)
    d.line(900, 450, 900, 510)
    d.line(350, 510, 1370, 510)
    d.line(350, 510, 350, 590, arrow=True)
    d.line(1370, 510, 1370, 590, arrow=True)
    d.text(390, 560, 'Confirmed outcome', 26)
    d.text(1410, 560, 'Response lost', 26)
    panel(d, 60, 590, 580, 200, 'Checkpoint result',
          ['Record success or known failure', 'Continue, finish or report failure'], AMBER)
    panel(d, 900, 590, 940, 200, 'Reconcile the operation',
          ['Look up status by operation ID when supported', 'Or retry with the same ID under an idempotency guarantee'], AMBER)
    d.line(1370, 790, 1370, 850)
    d.line(1130, 850, 1630, 850)
    for x in [1130, 1630]:
        d.line(x, 850, x, 910, arrow=True)
    panel(d, 900, 910, 460, 150, 'Outcome established', ['Checkpoint the result'], BLUE)
    panel(d, 1420, 910, 420, 150, 'Still uncertain', ['Explicit reconciliation work'], BLUE)
    d.text(60, 900, 'Retry the retained operation.', 29, True)
    d.text(60, 945, 'Do not ask the model to recreate it.', 27, True)
    d.text(60, 1002, 'Keep the identifier and arguments unchanged.', 24, color=MUTED)
    d.save('tool-outcomes')


def full_shell():
    d = canvas(2200, 1350, 'Execution and control inside the enterprise shell',
               'Shared enterprise capabilities above a horizontal request and result path. Session coordination and actors use durable state. Actors contain context building, a probabilistic core and tool execution. Dotted telemetry paths collect below.')
    panel(d, 350, 175, 1790, 140, 'Shared enterprise capabilities',
          ['Identity & access · Hosting & delivery · Resilience & recovery'], BLUE, 30)
    d.line(1245, 315, 1245, 355)
    d.line(350, 355, 2140, 355)
    d.line(350, 355, 350, 405)
    d.line(2140, 355, 2140, 405)
    d.text(1245, 392, 'Shared across the application and its interfaces', 24, center=True, color=MUTED)
    d.box(350, 415, 1790, 480, '#fffdf8', BLUE_EDGE)
    panel(d, 40, 560, 250, 210, ['Caller /', 'existing portal'], ['Request · Resume', 'Status · Result'])
    panel(d, 385, 560, 260, 210, ['Application', 'entry'], ['Traffic handling', 'Access & validation'])
    panel(d, 720, 560, 340, 210, ['Session / job', 'coordination'], ['Use platform coordination', 'Admission · Resume'])
    d.box(1135, 465, 535, 385, AMBER, AMBER_EDGE)
    d.text(1402, 510, 'Actor execution', 31, True, True)
    d.text(1402, 551, 'Framework restores and checkpoints', 24, center=True)
    panel(d, 1170, 585, 465, 100, 'Context → Probabilistic core', [], size=25)
    panel(d, 1170, 710, 465, 100, 'Handle result / Execute tools', [], size=25)
    d.line(1402, 685, 1402, 710, arrow=True)
    panel(d, 1770, 560, 335, 210, ['Business APIs', 'Enterprise EDW / BI'], ['Operational interfaces', 'Curated analytical access'])
    for left, right in [(290, 385), (645, 720), (1060, 1135)]:
        d.exchange(left, right, 615, 740)
    d.exchange(1670, 1770, 710, 760)
    d.text(337, 595, 'Request', 19, center=True)
    d.text(337, 776, 'Result', 19, center=True)
    panel(d, 720, 950, 950, 130, 'Framework / platform persistence + business records',
          ['Supported checkpoints & history · Linked operation outcomes · Artifact references'], BLUE)
    for x, start in [(890, 770), (1402, 850)]:
        d.line(x-18, start, x-18, 950, arrow=True)
        d.line(x+18, 950, x+18, start, arrow=True)
    d.line(750, 770, 750, 915, BLUE_EDGE, dashed=True)
    d.line(750, 915, 690, 915, BLUE_EDGE, dashed=True)
    d.line(1640, 850, 1640, 915, BLUE_EDGE, dashed=True)
    d.line(1640, 915, 1700, 915, BLUE_EDGE, dashed=True)
    for x, start in [(515, 770), (690, 915), (1700, 915), (1938, 770)]:
        d.line(x, start, x, 1120, BLUE_EDGE, dashed=True)
    d.line(515, 1120, 1938, 1120, BLUE_EDGE, dashed=True)
    d.line(1245, 1080, 1245, 1170, BLUE_EDGE, dashed=True, arrow=True)
    panel(d, 350, 1170, 1790, 130, 'Existing OpenTelemetry collection and investigation',
          ['Conversation · Job · Turn · Operation ID · State version · Queue delay · Dependency timing · Outcome'], BLUE)
    d.save('execution-in-the-shell')


if __name__ == '__main__':
    framework()
    workflow()
    context()
    sessions()
    recovery()
    tools()
    full_shell()
