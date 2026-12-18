"""Regenerate the Part 7 figures using Part 2's diagram primitives."""
import importlib.util
from pathlib import Path

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("shell", root / "scripts/draw-enterprise-shell.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
s.OUT = root / "content/writing/know-whether-the-work-was-useful/images"


def page(height, title, description):
    d = s.Diagram(1240, height, title, description)
    d.text(36, 41, "AGENTIC SYSTEMS, OUTSIDE IN   /   07", 18, True, color=s.MUTED)
    d.text(36, 93, title, 37, True)
    return d


def card(d, x, y, w, title, *rows, fill="white"):
    h = 58 + 27 * len(rows)
    edge = s.AMBER_EDGE if fill == s.AMBER else s.BLUE_EDGE
    d.box(x, y, w, h, fill, edge)
    d.text(x+w/2, y+34, title, 23, True, True)
    for i, row in enumerate(rows):
        d.text(x+w/2, y+65+i*27, row, 19, center=True, color=s.MUTED)


def path(d, *points, signal=False):
    for i, (a, b) in enumerate(zip(points, points[1:])):
        d.line(*a, *b, s.BLUE_EDGE if signal else s.INK, signal, i == len(points)-2)


def shell():
    d = page(839, "Where evaluation fits in the enterprise shell",
             "The portal receives the answer through the application edge. Execution records delivery. "
             "A separate queue feeds graders and human reviewers with scoped access to billing evidence. "
             "The shared OpenTelemetry pipeline carries operational signals and later findings.")
    d.box(36, 126, 1168, 73, s.BLUE, s.BLUE_EDGE)
    d.text(620, 156, "Shared enterprise platform", 22, True, True)
    d.text(620, 183, "Identity and access     ·     Hosting and delivery     ·     Recovery and replay", 20, center=True)
    card(d, 36, 248, 174, "Service rep", "Portal", "Reply shown")
    card(d, 280, 248, 210, "Application edge", "Ingress and routing", "Access checks")
    card(d, 560, 248, 298, "Execution and control", "Actor, tools and model", "Record the delivered turn", fill=s.AMBER)
    card(d, 928, 248, 276, "Business interfaces", "Billing and shipment APIs", "Enterprise EDW / BI")
    for a, b in [(210,280),(490,560),(858,928)]:
        d.exchange(a,b,280,331)
    d.text(36, 226, "LIVE REQUEST AND RESPONSE", 16, True, color=s.MUTED)
    # Telemetry uses the outer edge so that the business event never runs through the Collector.
    for x in [123,385,631,1153]:
        d.line(x,360,x,398,s.BLUE_EDGE,True)
    d.line(123,398,731,398,s.BLUE_EDGE,True)
    d.line(771,398,1046,398,s.BLUE_EDGE,True)
    d.line(1086,398,1153,398,s.BLUE_EDGE,True)
    path(d,(123,398),(123,691),signal=True)
    d.text(150, 430, "OpenTelemetry spans", 18, color=s.MUTED)
    path(d,(751,360),(751,454),(401,454),(401,504))
    d.text(470, 440, "Delivery event + turn ID", 19, True)
    path(d,(1066,360),(1066,475),(815,475),(815,504))
    d.text(876, 460, "Scoped evidence", 19, True)
    card(d, 248,504,306,"Evaluation queue","Sample delivered turns","Keep evidence references")
    card(d, 613,504,286,"Independent reviews","Rules and model judge","Billing specialists",fill=s.AMBER)
    card(d, 958,504,246,"Review records","Versions and verdicts","Linked by turn ID")
    path(d,(554,560),(613,560))
    path(d,(899,560),(958,560))
    path(d,(1081,616),(1081,653),(277,653),(277,691),signal=True)
    d.text(651,641,"Linked findings and review status",18,True,True,s.MUTED)
    card(d,36,691,343,"OpenTelemetry Collector","Filter and export","Operational + quality events",fill=s.BLUE)
    card(d,455,691,326,"Existing o11y backend","Compare turns and routes","Inspect retained traces",fill=s.BLUE)
    card(d,857,691,347,"Operations dashboard","Latency, errors and cost","Scores, audits and coverage",fill=s.BLUE)
    path(d,(379,747),(455,747))
    path(d,(781,747),(857,747))
    d.save("live-quality")


def sampling():
    d = page(806, "Who checks the answers that passed?",
             "Illustrative week. From 2,000 delivered answers, 100 are sampled at random. All 100 get "
             "automated grades. Billing independently reviews 20 of those 100 before grades are compared. "
             "Extra reviews of flagged answers have their own reporting.")
    d.text(36, 140, "RANDOM SAMPLE   /   Illustrative week", 18, True, color=s.MUTED)
    card(d,36,199,242,"2,000 answers","One per turn ID","All routes")
    card(d,350,199,268,"100 sampled","5% of deliveries","Select before grading",fill=s.BLUE)
    path(d,(278,255),(350,255))
    card(d,729,133,455,"Automated grading  ·  100","Check the decision and the explanation","Keep both results",fill=s.BLUE)
    card(d,729,314,455,"Blind human review  ·  20","Random 20% of the same 100","Billing sees the case and the answer",fill=s.AMBER)
    path(d,(618,255),(671,255),(671,189),(729,189))
    path(d,(671,255),(671,370),(729,370))
    path(d,(1184,189),(1210,189),(1210,504),(1160,504))
    path(d,(956,426),(956,461))
    card(d,350,461,810,"Compare the 20 pairs by turn ID","Preserve both grades. Resolve disagreements and check for false passes.",fill=s.AMBER)
    d.line(36,590,1204,590,s.BLUE_EDGE)
    d.text(36,628,"TARGETED REVIEW   /   Report separately",18,True,color=s.MUTED)
    card(d,36,662,357,"Investigate a signal","Reversal, correction or new route","Flag the original turn")
    card(d,459,662,321,"Billing work queue","Review the original evidence","Record the failure mode",fill=s.AMBER)
    card(d,846,662,358,"Regression cases","Add an approved test case","Replay before rollout",fill=s.BLUE)
    path(d,(393,718),(459,718))
    path(d,(780,718),(846,718))
    d.save("human-sampling")


def evidence():
    d = page(648, "Would billing have charged the fee?",
             "Two independent paths for Turn 1842. Billing applies the original agreement to the late arrival "
             "before seeing the answer the rep received. Comparing the paths reveals a missing exception.")
    d.text(36, 145, "Turn 1842    /    WHAT THE MODEL SAW", 19, True, color=s.MUTED)
    d.text(654, 145, "WHAT BILLING CAN VERIFY", 19, True, color=s.MUTED)
    for x, fill, edge, header, lines, decision in [
        (36, s.BLUE, s.BLUE_EDGE, "Final model request",
         ["Arrival at 12:18  ·  Window ends at noon", "Fee clause  ·  No exception in the prompt"],
         "Answer shown to the rep: charge"),
        (654, s.AMBER, s.AMBER_EDGE, "Shipment record + full agreement",
         ["Arrival at 12:18  ·  Window ends at noon", "Fee waived if the driver arrives late"],
         "Independent decision: waive"),
    ]:
        d.box(x, 164, 550, 142, "white", edge)
        d.text(x+275, 204, header, 27, True, True)
        for i, line in enumerate(lines):
            d.text(x+275, 245+i*33, line, 23, center=True, color=s.MUTED)
        path(d, (x+275,306), (x+275,351))
        d.box(x, 351, 550, 73, fill, edge)
        d.text(x+275, 396, decision, 26, True, True)
        path(d, (x+275,424), (x+275,483))
    d.box(36, 483, 1168, 135, "white", s.BLUE_EDGE)
    d.text(620, 525, "Compare the decisions, then check the explanation", 29, True, True)
    d.text(620, 564, "The fee clause is real. The late arrival makes the exception decisive.", 24, center=True)
    d.text(620, 597, "The trace tells us where the exception went missing.", 23, center=True, color=s.MUTED)
    d.save("independent-evidence")


def late_review():
    d = page(566, "Monday’s review belongs to Friday’s answer",
             "The turn ID links Friday’s delivery to Monday’s review. Keep the original delivery time "
             "and the review time. Update Friday’s quality score and measure the review delay separately.")
    d.line(68, 159, 1172, 159, s.BLUE_EDGE)
    for x, day, action, lines, fill, edge in [
        (68, "FRIDAY", "Reply displayed", ("Turn 1842  ·  Alternate route", "Save the original trace ID"), s.BLUE, s.BLUE_EDGE),
        (472, "WEEKEND", "New release", ("Prompt changes", "New turns use the fix"), "white", s.BLUE_EDGE),
        (876, "MONDAY", "Billing flags the error", ("Review of Turn 1842", "Link to the original trace"), s.AMBER, s.AMBER_EDGE),
    ]:
        d.parts.append(f'<circle cx="{x}" cy="159" r="11" fill="{edge}" stroke="{s.PAPER}" stroke-width="4"/>')
        d.text(x, 139, day, 18, True, color=s.MUTED)
        d.box(x-32, 187, 360, 142, fill, edge)
        d.text(x+148, 227, action, 26, True, True)
        for i, line in enumerate(lines):
            d.text(x+148, 270+i*31, line, 22, center=True, color=s.MUTED)
    path(d, (1056,329), (1056,381), (188,381), (188,329))
    d.text(620, 368, "Join by turn ID  ·  Keep both verdicts", 23, True, True)
    d.line(36, 416, 1204, 416, s.BLUE_EDGE)
    for x, title, detail in [
        (36, "Group by delivery time", "Grade Friday’s release and route."),
        (660, "Measure review delay", "Time from display to billing’s decision."),
    ]:
        d.text(x, 465, title, 27, True)
        d.text(x, 507, detail, 24, color=s.MUTED)
    d.save("late-review")


def traces():
    d = page(612, "Same wrong answer. Where did the exception go?",
             "Turn 1842 retrieved the exception and lost it during context reduction. Turn 1907 never "
             "retrieved it. Neither final prompt included the exception, so neither tests rule application.")
    d.text(36, 141, "ALTERNATE ROUTE    /    BOTH ANSWERS SAID TO CHARGE THE FEE", 18, True, color=s.MUTED)
    for x, title, arrival in [(523, "Turn 1842", "18 minutes late"), (992, "Turn 1907", "23 minutes late")]:
        d.text(x, 202, title, 30, True, True)
        d.text(x, 235, arrival, 22, center=True, color=s.MUTED)
    d.line(36, 252, 1204, 252, s.BLUE_EDGE)
    for i, label in enumerate(["Agreement", "Retrieved", "Final prompt"]):
        y = 271 + 80*i
        d.text(36, y+39, label, 26, True)
        for j, x in enumerate([310, 779]):
            lost = i+j >= 2
            first = i+j == 2
            d.box(x, y, 425, 59, s.AMBER if first else ("white" if lost else s.BLUE),
                  s.AMBER_EDGE if first else s.BLUE_EDGE, 8)
            d.text(x+212, y+38, ("Exception missing" if first else "Fee clause only") if lost
                   else "Fee clause + exception", 24, first, True)
    d.line(36, 515, 1204, 515, s.BLUE_EDGE)
    d.text(36, 567, "Fix", 26, True)
    d.text(523, 567, "Keep linked clauses together", 25, True, True)
    d.text(992, 567, "Fetch the linked exception", 25, True, True)
    d.save("where-evidence-went")


def replay():
    d = page(680, "Would changing the model fix this?",
             "Run the same disputes through the full application and then through both models "
             "with identical evidence. Compare each recommendation with billing’s expected decision.")
    d.text(36, 145, "BILLING’S TEST CASES    /    DELIVERY WINDOW ENDS AT NOON", 19, True, color=s.MUTED)
    for x, fact, expected in [(36, "11:58 arrival", "Apply the fee"),
                              (440, "12:18 or 12:23 arrival", "Waive the fee"),
                              (844, "Arrival time missing", "Ask the rep to verify")]:
        d.box(x, 166, 360, 108, s.AMBER, s.AMBER_EDGE)
        d.text(x+180, 206, fact, 25, True, True)
        d.text(x+180, 246, expected, 24, center=True)
    d.line(36, 313, 1204, 313, s.BLUE_EDGE)
    for x, title, inputs, execution, outcome in [
        (36, "Replay the application", "Start with the original dispute.",
         "Search  →  Build context  →  Answer", "Did the rep get sound advice in time?"),
        (654, "Compare the models", "Supply identical facts and full terms.",
         "Repeat on primary and alternate", "Can each model apply the rule?"),
    ]:
        d.text(x+275, 365, title, 29, True, True)
        d.box(x, 391, 550, 114, "white", s.BLUE_EDGE)
        d.text(x+275, 433, inputs, 24, center=True)
        d.text(x+275, 473, execution, 23, center=True, color=s.MUTED)
        path(d, (x+275,505), (x+275,555))
        d.box(x, 555, 550, 86, s.BLUE, s.BLUE_EDGE)
        d.text(x+275, 606, outcome, 24, True, True)
    d.save("replay-the-disputes")


if __name__ == "__main__":
    shell()
    sampling()
    evidence()
    late_review()
    traces()
    replay()
