
import networkx as nx


class DependencyIntelligence:

    def __init__(self):

        self.graph = nx.DiGraph()

        dependencies = [
            ("Income Certificate", "Document Verification"),
            ("Caste Certificate", "Document Verification"),
            ("Bank Verification", "Application Processing"),
            ("Document Verification", "Application Processing"),
            ("Application Processing", "Final Decision")
        ]

        self.graph.add_edges_from(dependencies)

    def analyze(self, application):

        problems = []

        if application["bank_verification"] == "Pending":
            problems.append("Bank Verification")

        if (
            application["document_status"] == "Invalid"
            or application["missing_documents"] > 0
        ):
            problems.append("Document Verification")

        affected_stages = set()

        for problem in problems:
            affected_stages.update(
                nx.descendants(self.graph, problem)
            )

        root_causes = []

        for problem in problems:

            upstream = nx.ancestors(self.graph, problem)

            has_upstream_problem = any(
                other in upstream
                for other in problems
                if other != problem
            )

            if not has_upstream_problem:
                root_causes.append(problem)

        return {
            "problems": problems,
            "root_causes": root_causes,
            "affected_stages": sorted(affected_stages)
        }
