"""Render the Part 6 revisions to the model and retrieval diagrams."""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("shell", ROOT / "scripts/draw-enterprise-shell.py")
shell = importlib.util.module_from_spec(spec)
spec.loader.exec_module(shell)
shell.OUT = ROOT / "content/writing/make-capacity-cost-and-failover-part-of-the-design/images"
shell.OUT.mkdir(parents=True, exist_ok=True)


def canvas(title, description):
    d = shell.Diagram(1100, 650, title, description)
    d.text(32, 40, "AGENTIC SYSTEMS, OUTSIDE IN   /   06", 16, True, color=shell.MUTED)
    d.text(32, 93, title, 36, True)
    return d


def block(d, x, y, w, heading, detail, fill="white"):
    d.box(x, y, w, 90, fill, shell.BLUE_EDGE)
    d.text(x + w / 2, y + 36, heading, 23, True, True)
    d.text(x + w / 2, y + 66, detail, 18, center=True, color=shell.MUTED)


def branch(d, x, y1, y2, end):
    """Send calls right and return results left along separate buses."""
    d.line(x, 305, x + 26, 305)
    d.line(x + 26, y1, x + 26, y2)
    d.line(x + 52, y1 + 27, x + 52, y2 + 27)
    d.line(x + 52, 332, x, 332, arrow=True)
    for y in (y1, y2):
        d.line(x + 26, y, end, y, arrow=True)
        d.line(end, y + 27, x + 52, y + 27, arrow=True)


def telemetry(d, details):
    for x, bottom in ((152, 365), (497, 365), (884, 440)):
        d.line(x, bottom, x, 539, shell.BLUE_EDGE, dashed=True)
    d.box(32, 539, 1036, 80, shell.BLUE, shell.BLUE_EDGE)
    d.text(55, 572, "Observability", 21, True)
    d.text(55, 598, details, 18)


def stage(d, x, w, title, lines, fill):
    d.box(x, 338, w, 144, fill, shell.BLUE_EDGE)
    d.text(x + 16, 376, title, 26, True)
    for i, line in enumerate(lines):
        d.text(x + 16, 408 + 25*i, line, 19)


def model():
    d = shell.Diagram(1640, 925, "Two queues share one serving pool",
                      "The actor sizes context for eligible models. Priority and standard queues feed a shared "
                      "scheduler. The admitter checks the proposed route in a transaction against "
                      "the capacity ledger. Only a committed grant can dispatch. Size feedback returns "
                      "to the actor, and a revised context goes through the queue again.")
    d.text(36, 43, "AGENTIC SYSTEMS, OUTSIDE IN   /   MODEL ROUTING UNDER LOAD", 19, True, color=shell.MUTED)
    d.text(36, 99, "Two queues share one serving pool", 43, True)
    d.box(411, 141, 831, 113, shell.BLUE, shell.BLUE_EDGE)
    d.text(430, 178, "Shared transactional store", 27, True)
    d.text(430, 209, "Queue rows, claims, fairness holds", 21)
    d.text(430, 235, "Request ID, revision, lease generation", 18, color=shell.MUTED)
    d.line(823, 190, 823, 240, shell.BLUE_EDGE)
    d.text(850, 209, "Capacity ledger and grants", 21)
    d.text(850, 235, "Quota scopes, live holds, reservations", 18, color=shell.MUTED)
    for x in (470, 716, 1015):
        d.line(x, 338, x, 256, arrow=True)
    d.text(1028, 289, "Lock, check, debit", 18)
    d.text(1028, 314, "and commit grant", 18)
    d.text(36, 309, "PER ACTOR", 18, True, color=shell.MUTED)
    d.text(1204, 308, "AFTER COMMIT", 18, True, color=shell.MUTED)

    d.box(36, 319, 295, 61, shell.AMBER, shell.AMBER_EDGE)
    d.text(51, 346, "Task selector", 24, True)
    d.text(51, 370, "Eligible models, prompts and tools", 17)
    d.line(180, 380, 180, 401, arrow=True)
    d.box(36, 402, 295, 80, shell.AMBER, shell.AMBER_EDGE)
    d.text(51, 432, "Context builder", 24, True)
    d.text(51, 458, "Pin evidence. Size each route.", 19)
    d.line(331, 445, 357, 445)
    d.line(357, 375, 357, 450)
    for y, name, order in ((341, "Priority queue", "Live · by deadline"),
                           (416, "Standard queue", "Batch · oldest first")):
        d.box(384, y, 176, 67, "white", shell.BLUE_EDGE)
        d.text(472, y+28, name, 20, True, True)
        d.text(472, y+52, order, 17, center=True)
        d.line(357, y+34, 384, y+34, arrow=True)
        d.line(560, y+34, 602, y+34, arrow=True)
    stage(d, 602, 230, "Scheduler",
          ["Claim next request.", "Pick eligible endpoint.", "Propose cost and route."], shell.AMBER)
    stage(d, 895, 227, "Admitter",
          ["Check claim + limits.", "Reserve one route", "or return limiting quota."], shell.AMBER)
    stage(d, 1180, 197, "Dispatcher",
          ["Claim grant once.", "Use its provider", "adapter and config."], "white")
    stage(d, 1434, 173, "Local pool",
          ["Managed model", "endpoint or", "GPU replicas"], shell.BLUE)
    for left, right in ((832, 895), (1122, 1180), (1377, 1434)):
        d.line(left, 408, right, 408, arrow=True)
    d.line(1013, 482, 1013, 523)
    d.line(1013, 523, 773, 523)
    d.line(773, 523, 773, 484, arrow=True)
    d.text(855, 553, "Declined · limit and retry time", 18, center=True)
    d.line(669, 482, 669, 557)
    d.line(669, 557, 181, 557)
    d.line(181, 557, 181, 484, arrow=True)
    d.text(419, 591, "Token ceiling → actor rebuilds and requeues", 19, center=True)
    d.line(1279, 482, 1279, 579)
    d.line(1279, 579, 1080, 579)
    d.line(1080, 579, 1080, 484, arrow=True)
    d.text(1220, 607, "Settle grant from outcome", 18, center=True)
    d.line(1520, 482, 1520, 664)
    d.line(1520, 664, 78, 664)
    d.line(78, 664, 78, 484, arrow=True)
    d.text(805, 650, "Model result returns to the actor through the adapter", 20, center=True)
    d.box(36, 690, 769, 79, "white", shell.BLUE_EDGE)
    d.text(52, 721, "Priority allowance", 23, True)
    d.text(52, 749, "Hold the next refill when a waiting live turn needs it.", 20)
    d.box(827, 690, 780, 79, "white", shell.BLUE_EDGE)
    d.text(845, 721, "Standard allowance", 23, True)
    d.text(845, 749, "Borrow surplus within the batch concurrency cap.", 20)
    d.box(36, 816, 1571, 70, shell.BLUE, shell.BLUE_EDGE)
    d.text(56, 858, "Observability", 23, True)
    d.text(225, 858, "Correlate actor, queue, scheduler, ledger and dispatch by turn, context revision and attempt ID.", 21)
    d.save("model-admission")


def reservation_race():
    d = shell.Diagram(1160, 684, "Two workers, one remaining slot",
                      "Two different requests share a pool. A locks the pool row while B waits. "
                      "A commits its reservation and releases the lock. B sees zero capacity and "
                      "records a wait. The adapter can now dispatch A without holding a database lock.")
    d.text(36, 46, "AGENTIC SYSTEMS, OUTSIDE IN   /   ADMISSION TRANSACTION", 18, True, color=shell.MUTED)
    d.text(36, 104, "Two workers, one remaining slot", 40, True)
    d.text(36, 146, "Both calls have enough tokens. Both workers saw the same free slot.", 22)
    columns = ((36, 329, "Admission worker A"), (373, 403, "Authoritative pool row"),
               (784, 340, "Admission worker B"))
    for x, width, title in columns:
        d.box(x, 184, width, 53, shell.BLUE, shell.BLUE_EDGE)
        d.text(x+width/2, 218, title, 23, True, True)
    rows = [
        ("Lock pool for attempt A.", "1 free  ·  A holds the row lock", "Request the same lock. Wait."),
        ("Debit slot and write grant A.", "0 free  ·  changes uncommitted", "Still waiting for A."),
        ("Commit. Grant A can dispatch.", "0 free  ·  A releases the lock", "Acquire lock. Read 0 free."),
        ("Call provider after commit.", "0 free  ·  only grant A exists", "Record wait. Commit. No call."),
    ]
    for i, row in enumerate(rows):
        y = 250 + i*78
        for (x, w, _), value in zip(columns, row):
            d.box(x, y, w, 64, shell.AMBER if x == 373 else "white", shell.BLUE_EDGE)
            d.text(x+w/2, y+40, value, 20, center=True)
    d.text(36, 611, "If A rolls back, B reads one free slot and can take it.", 25, True)
    d.text(36, 648, "The transaction ends before dispatch. The durable reservation lives until settlement.", 21)
    d.save("last-capacity-slot")


def routing_view(name, title, shared, destinations, example):
    """The home scheduler selects one destination. Each destination owns admission."""
    d = shell.Diagram(1320, 730, title, 'A scheduler beside the home queues selects one healthy destination. '
                      'A shared budget owner delegates bounded allowances. Each destination admitter '
                      'checks its allowance and its own serving limits before calling its endpoint.')
    d.text(35, 44, 'AGENTIC SYSTEMS, OUTSIDE IN   /   HEALTHY CAPACITY', 18, True, color=shell.MUTED)
    d.text(35, 93, title, 38, True)

    d.box(35, 144, 425, 344, shell.PAPER, shell.AMBER_EDGE)
    d.text(55, 180, 'APPLICATION HOME', 20, True, color=shell.MUTED)
    d.text(55, 218, 'Actor submits one model turn', 22)
    for x, label in ((55, 'Priority queue'), (251, 'Standard queue')):
        d.box(x, 237, 180, 48)
        d.text(x + 90, 267, label, 20, True, True)
        d.line(x + 90, 286, x + 90, 326, arrow=True)
    d.box(55, 327, 376, 127, shell.AMBER, shell.AMBER_EDGE)
    d.text(72, 364, 'Placement scheduler', 26, True)
    d.text(72, 398, 'Claim turn and select destination', 20)
    d.text(72, 429, 'by eligibility, wait and deadline.', 20)

    # Fan out one offer. Health and headroom reports guide placement only.
    d.line(431, 388, 535, 388)
    d.line(535, 326, 535, 470)
    for y in (326, 470):
        d.line(535, y, 625, y, arrow=True)
    d.text(543, 366, 'one', 18, color=shell.MUTED)
    d.text(543, 389, 'offer', 18, color=shell.MUTED)

    d.box(625, 129, 660, 100, shell.BLUE, shell.BLUE_EDGE)
    d.text(645, 165, shared[0], 24, True)
    d.text(645, 199, shared[1], 20)
    # Dashed lines are advance allocations. Route them outside both lanes.
    d.line(1258, 229, 1258, 249, shell.BLUE_EDGE, dashed=True)
    d.line(1258, 249, 1302, 249, shell.BLUE_EDGE, dashed=True)
    d.line(1302, 249, 1302, 471, shell.BLUE_EDGE, dashed=True)
    for y, (location, budget, serving) in zip((269, 413), destinations):
        d.box(625, y, 660, 115, 'white', shell.BLUE_EDGE)
        d.text(644, y+29, location, 20, True, color=shell.MUTED)
        d.text(644, y+64, 'Admitter + local ledger', 23, True)
        d.text(644, y+94, budget, 18)
        d.line(983, y+56, 1034, y+56, arrow=True)
        d.text(1045, y+61, 'Adapter', 22, True)
        d.text(1045, y+92, serving, 18)
        d.line(1302, y+57, 1285, y+57, shell.BLUE_EDGE, dashed=True, arrow=True)
    for y in (359, 503):
        d.line(625, y, 597, y)
    d.line(597, 359, 597, 570)
    d.line(597, 570, 215, 570)
    d.line(215, 570, 215, 489, arrow=True)
    d.text(420, 600, 'Selected destination returns result or admission decline', 19, center=True)
    d.box(35, 615, 1250, 78, shell.BLUE, shell.BLUE_EDGE)
    d.text(55, 648, 'Routing example', 20, True)
    d.text(55, 676, example, 20)
    d.save(name)


def healthy_routing():
    routing_view(
        'regional-placement', 'One scheduler can place work in either region',
        ('Shared account quota · 100k input tokens per window',
         'Budget allocator assigns 70k to A and 30k to B before scheduling.'),
        [('REGION A · HOME', 'A share + regional limits + free slots', 'Regional endpoint A'),
         ('REGION B', 'B share + regional limits + free slots', 'Regional endpoint B')],
        'The rep’s prompt needs 4k tokens. A has 2k left, so the scheduler sends the call to B.')
    routing_view(
        'cross-cloud-placement', 'One scheduler can also place work across clouds',
        ('Shared application spend ceiling',
         'Allocate bounded dollar amounts to each cloud for the budget period.'),
        [('CLOUD A', 'A spend share + A quota or GPU slots', 'Model route A'),
         ('CLOUD B', 'B spend share + B quota or GPU slots', 'Model route B')],
        'A is full. Offer the turn to B only if its model, data location, price and finish time fit the task.')


def regional_capacity():
    d = shell.Diagram(1200, 696, "Give the application a second home",
                      "A resilient entry point routes to the active home. Region A owns the queue "
                      "and state store until promotion fences A. Region B has a warm application, "
                      "a replica of the durable case state and its own serving allowance.")
    d.text(35, 45, "AGENTIC SYSTEMS, OUTSIDE IN   /   REGIONAL RECOVERY", 18, True, color=shell.MUTED)
    d.text(35, 97, "Give the application a second home", 39, True)
    d.box(35, 140, 237, 74, shell.BLUE, shell.BLUE_EDGE)
    d.text(153, 184, "Application entry", 23, True, True)
    for x, title, app, data, detail in (
        (35, "A  /  ACTIVE HOME", "Application + scheduler", "Writable store", "Queues, case checkpoints and grants"),
        (687, "B  /  WARM STANDBY", "Application + standby scheduler", "Replica until promotion", "Same queues, checkpoints and grants"),
    ):
        d.box(x, 287, 477, 265, shell.PAPER, shell.BLUE_EDGE)
        d.text(x+18, 320, title, 18, True, color=shell.MUTED)
        d.box(x+17, 340, 443, 70, shell.AMBER, shell.AMBER_EDGE)
        d.text(x+33, 370, app, 23, True)
        d.text(x+33, 397, "Regional model capacity and access to business APIs", 16)
        d.line(x+236, 410, x+236, 445, arrow=True)
        d.box(x+17, 447, 443, 86, shell.BLUE, shell.BLUE_EDGE)
        d.text(x+33, 482, data, 23, True)
        d.text(x+33, 514, detail, 19)
    d.line(153, 214, 153, 285, arrow=True)
    d.text(171, 260, "Normal traffic", 18)
    d.line(272, 177, 927, 177, dashed=True)
    d.line(927, 177, 927, 285, dashed=True, arrow=True)
    d.text(587, 163, "After B takes ownership", 20, True, center=True)
    d.line(496, 490, 702, 490, arrow=True)
    d.text(600, 473, "Replicate", 19, True, center=True)
    d.box(35, 600, 1129, 65, "white", shell.BLUE_EDGE)
    d.text(58, 640, "Takeover", 22, True)
    d.text(180, 640, "Fence A  →  promote B  →  route traffic to B  →  resume priority work", 23)
    d.save("regional-capacity")


def retrieval():
    d = canvas("Can the rep still read the fee clause?",
               "During recovery the alternate must enforce current permissions and return the applicable document revision.")
    d.box(32, 118, 1036, 62, shell.BLUE, shell.BLUE_EDGE)
    d.text(52, 157, "Agreement lookup", 21, True)
    d.text(260, 157, "Use a secondary with the applicable revision and current permissions.", 20)
    block(d, 32, 275, 240, "Case actor", "Shipment and caller", shell.AMBER)
    block(d, 345, 275, 305, "Scoped search + read", "Enforce access and revision", shell.AMBER)
    d.exchange(272, 345, 305, 332)
    block(d, 730, 211, 338, "Serving index", "Unavailable in Region A", shell.BLUE)
    block(d, 730, 350, 338, "Secondary index", "Check access and freshness", shell.BLUE)
    branch(d, 650, 240, 382, 730)
    d.line(942, 180, 942, 210, shell.BLUE_EDGE, arrow=True)
    d.text(730, 332, "PRIMARY UNAVAILABLE", 16, True, color=shell.MUTED)
    d.box(52, 463, 557, 45, shell.PAPER, shell.AMBER_EDGE)
    d.text(65, 493, "No eligible copy? Keep the dispute open for follow-up.", 20)
    telemetry(d, "Trace the agreement revision, access decision, search latency, sections read and replica lag.")
    d.save("retrieval-recovery")


if __name__ == "__main__":
    model()
    reservation_race()
    healthy_routing()
    regional_capacity()
    retrieval()
