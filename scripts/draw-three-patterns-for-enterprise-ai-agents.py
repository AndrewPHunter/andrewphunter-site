"""Render the companion essay using the enterprise shell's SVG primitives."""
import importlib.util
from pathlib import Path

root = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("shell", root / "scripts/draw-enterprise-shell.py")
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
s.OUT = root / "content/writing/three-patterns-for-enterprise-ai-agents/images"
s.OUT.mkdir(exist_ok=True, parents=True)


def page(height, title, description):
    d = s.Diagram(1240, height, title, description)
    d.text(36, 42, "AGENTIC SYSTEMS, OUTSIDE IN   /   COMPANION", 18, True, color=s.MUTED)
    d.text(36, 96, title, 37, True)
    return d


def card(d, cx, y, width, title, *lines, fill="white"):
    d.box(cx-width/2, y, width, 62 + 31 * len(lines), fill,
          s.AMBER_EDGE if fill == s.AMBER else s.BLUE_EDGE)
    d.text(cx, y+38, title, 25, True, True)
    for i, line in enumerate(lines):
        d.text(cx, y+73+i*31, line, 22, center=True, color=s.MUTED)


def path(d, *points):
    for i, (a, b) in enumerate(zip(points, points[1:])):
        d.line(*a, *b, arrow=i == len(points)-2)


def down(d, x, a, b):
    path(d, (x,a), (x,b))


def exchange(d, x, a, b, request, reply, offset=44):
    down(d,x-offset,a,b)
    down(d,x+offset,b,a)
    y=(a+b)/2+6
    d.text(x-offset-12,y,request,18,True)
    d.parts[-1] = d.parts[-1].replace('anchor="start"', 'anchor="end"')
    d.text(x+offset+12,y,reply,18,True)


def choices():
    d = page(887, "Three patterns for enterprise AI agents",
             "The model can select read-only queries, an actor can run the procedure, or an orchestrator can own the request and use model-led discovery alongside required work.")
    for x in (418,822):
        d.line(x,146,x,846,s.BLUE_EDGE,True)
    for x,title,subtitle in [(216,"Tool Loop","Read-only discovery"),
                             (620,"Actor","Application owns the work"),
                             (1024,"Orchestrator","Actor coordinates discovery")]:
        d.text(x,171,title,28,True,True)
        d.text(x,208,subtitle,22,True,True,s.MUTED)
    card(d,216,248,312,"Model","Chooses the next","query and arguments",fill=s.AMBER)
    card(d,216,458,312,"Harness","Runs each call")
    card(d,216,623,312,"Read-only tools","Search and lookup",fill=s.BLUE)
    exchange(d,216,372,458,"Tool call","Result",34)
    exchange(d,216,551,623,"Call","Reply",34)
    for x,title,l1,l2,mid,middle,low,lower,ask,answer in [
            (620,"Application actor","Tracks state and","selects each step","Model","Interpret or classify","Business services","Execute operations","Task","Result"),
            (1024,"Orchestrator","An actor owns","the whole request","Tool Loop","Read-only discovery","Other actors","Carry out the work","Question","Findings")]:
        card(d,x,248,312,title,l1,l2,fill=s.AMBER)
        card(d,x,458,280,mid,middle)
        card(d,x,623,280,low,lower,fill=s.BLUE)
        exchange(d,x,372,458,ask,answer,34)
        path(d,(x-156,303),(x-178,303),(x-178,651),(x-140,651))
        path(d,(x+140,688),(x+178,688),(x+178,303),(x+156,303))
    for x,l1,l2 in [(216,"Each result informs","the next tool choice."),
                    (620,"The actor tracks progress","through the procedure."),
                    (1024,"The model explores.","The actor coordinates.")]:
        d.text(x,793,l1,22,True,True)
        d.text(x,827,l2,22,True,True)
    d.save("who-chooses")


def directed():
    d = page(767, "The Actor",
             "The application actor accepts a message and restores progress. It can request a judgment, save a transition or call a service independently. A later event resumes the work.")
    card(d,620,145,476,"Incoming message","New request or service callback")
    down(d,620,238,310)
    card(d,620,310,1096,"Application actor","Use current state to choose the next operation",fill=s.AMBER)
    for x,title,l1,l2,request,response,fill in [
            (218,"Model","Interpret a request","or classify an item","Task","Result","white"),
            (620,"Durable state","Record progress and","outstanding requests","Save","Load",s.BLUE),
            (1022,"Business service","Perform a defined","business operation","Call","Status",s.BLUE)]:
        exchange(d,x,403,525,request,response,34)
        card(d,x,525,355,title,l1,l2,fill=fill)
    d.text(620,713,"The actor can continue on a callback without invoking the model again.",23,True,True)
    d.save("actor-first")


def direct():
    d = page(747, "The Tool Loop",
             "The model chooses where to look next. The harness uses read-only tools to retrieve documents and business records, then returns evidence to the model.")
    card(d,620,147,518,"Model","Choose what to look up next",fill=s.AMBER)
    exchange(d,620,240,340,"Query","Working context",48)
    card(d,620,340,518,"Agent harness","Select evidence for the next model call")
    for x,name,detail,action,result in [
        (321,"Document search","Find passages and follow references","Search","Passages"),
        (919,"Business queries","Read records, measures and status","Lookup","Results")]:
        a=x+128 if x<620 else x-128
        exchange(d,a,433,545,action,result,42)
        card(d,x,545,552,name,detail,fill=s.BLUE)
    d.text(620,705,"Both paths are read-only. The model can follow a lead or return its findings.",23,True,True)
    d.save("direct-execution")


def orchestration():
    d = page(994, "The Orchestrator",
             "The orchestrator receives the original inquiry. It can start required work independently of the model, use discovery to identify additional work and combine the outcomes.")
    card(d,620,145,640,"Original inquiry","The caller’s message and supporting information")
    exchange(d,620,238,324,"Request","Reply",50)
    card(d,620,324,1144,"Orchestrator · application actor",
         "Own the request, coordinate the work and assemble the reply",
         "Decide what must run and what depends on the findings",fill=s.AMBER)
    exchange(d,320,448,565,"Delegate","Status",42)
    exchange(d,920,448,565,"Inquiry","Findings",42)
    card(d,320,565,544,"Business actors and services",
         "Perform required work and report outcomes",
         "Accept further work as the inquiry develops",fill=s.BLUE)
    card(d,920,565,544,"Tool Loop",
         "Investigate with read-only tools",
         "Use the replies to refine the questions")
    exchange(d,920,689,786,"Question","Evidence",42)
    card(d,920,786,544,"Tools and specialists","Search records or consult an expert",fill=s.BLUE)
    d.text(320,816,"Required work can start",24,True,True)
    d.text(320,850,"before discovery finishes.",24,True,True)
    d.line(46,915,1194,915,s.BLUE_EDGE,True)
    d.text(620,962,"The model decides what to ask next. The actor decides when the work is complete.",23,True,True)
    d.save("delegate-correction")


if __name__ == "__main__":
    choices()
    directed()
    direct()
    orchestration()
