import sys

from pyshacl import validate
from rdflib import Graph
from rdflib.namespace import SH

ok, report, _ = validate(Graph().parse("reading.ttl"), shacl_graph=Graph().parse(sys.argv[1]))
print("Passes:", ok)
for problem in sorted(report.subjects(SH.resultPath), key=lambda p: report.value(p, SH.resultPath)):
    field = report.value(problem, SH.resultPath).split("/")[-1]
    rule = report.value(problem, SH.sourceConstraintComponent).split("#")[-1]
    print(field, rule)
