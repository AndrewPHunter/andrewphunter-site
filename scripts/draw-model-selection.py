"""Editable diagrams for Which Models, Through Which Providers?"""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('shell', ROOT / 'scripts/draw-enterprise-shell.py')
shell = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shell)
shell.OUT = ROOT / 'content/writing/which-models-through-which-providers/images'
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


def operating():
    d = canvas(2100, 1150, 'Who operates the model?',
               'Three alternative access arrangements beneath a common application boundary. Provider-operated model services transfer serving work; team-operated serving retains it. Each path returns results and requires task evaluation.')
    panel(d, 60, 175, 1980, 150, 'Application: actor, context and provider adapter',
          ['We own task behavior, configuration, result handling and evidence of useful outcomes'], AMBER)
    for x in [370, 1050, 1730]:
        d.line(x-35, 325, x-35, 445, arrow=True)
        d.line(x+35, 445, x+35, 325, arrow=True)
        d.text(x+65, 380, 'Call / result', 23)
    columns = [
        (60, 'Enterprise model service', BLUE, 'START HERE',
         ['Provider operates model serving', 'Use the existing platform relationship', 'Select a supported model and deployment'],
         ['Change when a required capability,', 'service arrangement or measured value', 'is unavailable on this platform.']),
        (740, 'Direct model-vendor API', BLUE, 'A SEPARATE SERVICE RELATIONSHIP',
         ['Vendor operates model serving', 'We integrate its API and access controls', 'Separate usage, support and data terms'],
         ['Choose for a material feature, version', 'or economic advantage that earns', 'the additional integration work.']),
        (1420, 'Team-operated serving', AMBER, 'MORE CONTROL AND OPERATING WORK',
         ['We operate the serving engine', 'Own capacity, rollout and recovery', 'Own performance under actual demand'],
         ['Choose for required isolation,', 'runtime control or sustained economics', 'the team can demonstrate and support.']),
    ]
    for x, title, fill, label, body, reason in columns:
        panel(d, x, 445, 620, 235, title, body, fill)
        d.text(x+310, 735, label, 22, True, True)
        for i, line in enumerate(reason):
            d.text(x+310, 785+35*i, line, 25, center=True)
    panel(d, 60, 935, 1980, 155, 'Open weights and customization do not determine hosting',
          ['Managed services can serve open weights or customized models. Our own serving stack can use unmodified weights.',
           'Every arrangement needs task evaluation, identifiable versions and a recovery plan.'], BLUE)
    d.save('model-operating-choices')


def routing():
    d = canvas(2220, 1350, 'Select the task, then call the chosen provider',
               'Known task types determine the initial model route. Optional classification handles mixed inputs. The actor calls a provider adapter and receives results. Provider choices are alternatives, and shared observability covers execution and model outcomes.')
    panel(d, 60, 175, 2100, 130, 'Inherited enterprise shell',
          ['Workload identity · Approved connectivity · Delivery and recovery · Existing business and analytical interfaces'], BLUE)
    panel(d, 60, 490, 420, 230, ['Actor and', 'context builder'],
          ['Task · State · Evidence', 'Consumes result; continues work'], AMBER)
    panel(d, 580, 490, 460, 230, ['Task-to-model', 'selection'],
          ['Explicit task mapping by default', 'Model + prompt + tool configuration'])
    panel(d, 1140, 490, 360, 230, ['Provider', 'adapter'],
          ['Request and result handling', 'Preserve required capabilities'])
    for left, right in [(480, 580), (1040, 1140)]:
        d.exchange(left, right, 565, 650)
    d.text(530, 535, 'Call', 22, center=True)
    d.text(530, 690, 'Result', 22, center=True)
    d.text(1090, 535, 'Call', 22, center=True)
    d.text(1090, 690, 'Result', 22, center=True)

    d.box(1640, 345, 520, 750, '#fffdf8', BLUE_EDGE)
    d.text(1900, 385, 'CHOSEN MODEL ENDPOINT', 23, True, True)
    for y, title, lines, fill in [
        (420, 'Enterprise model service', ['Initial managed path'], BLUE),
        (650, 'Direct vendor API', ['When the task warrants it'], BLUE),
        (880, 'Team-operated endpoint', ['When operating it is justified'], AMBER),
    ]:
        panel(d, 1670, y, 460, 150, title, lines, fill)
        d.line(1550, y+45, 1670, y+45, arrow=True)
        d.line(1670, y+115, 1595, y+115, arrow=True)
    d.line(1500, 565, 1550, 565)
    d.line(1550, 465, 1550, 925)
    d.line(1595, 535, 1595, 995)
    d.line(1595, 650, 1500, 650, arrow=True)
    d.text(1900, 1070, 'Routes are alternatives, not fan-out.', 23, center=True)

    panel(d, 580, 850, 460, 175, 'Optional task classifier',
          ['Only for genuinely mixed inputs', 'Uncertain → evaluated fallback'], BLUE)
    d.line(810, 850, 810, 720, BLUE_EDGE, dashed=True, arrow=True)
    d.text(120, 875, 'Selection lives in application code.', 23)
    d.text(120, 920, 'A router service is optional.', 23)
    d.text(120, 990, 'Capacity and failover come later.', 23, True)

    d.line(1000, 720, 1000, 780, BLUE_EDGE, dashed=True)
    d.line(1000, 780, 1080, 780, BLUE_EDGE, dashed=True)
    d.line(1040, 950, 1080, 950, BLUE_EDGE, dashed=True)
    for x, start in [(80, 720), (1080, 780), (1320, 720), (1900, 1095)]:
        d.line(x, start, x, 1140, BLUE_EDGE, dashed=True)
    d.line(80, 1140, 1900, 1140, BLUE_EDGE, dashed=True)
    d.line(1110, 1140, 1110, 1190, BLUE_EDGE, dashed=True, arrow=True)
    panel(d, 60, 1190, 2100, 130, 'Shared observability and evaluation',
          ['Task · Route · Model and configuration version · Latency · Usage · Validation · Completed business outcome'], BLUE)
    d.save('task-and-provider-routing')


if __name__ == '__main__':
    operating()
    routing()
