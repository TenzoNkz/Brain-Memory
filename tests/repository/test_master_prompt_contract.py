"""Regression tests for the Parent Master Prompt governance contract."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]


def read_repo_file(relative_path: str) -> str:
    path = ROOT / relative_path
    if not path.is_file():
        raise AssertionError(f"Required repository file is missing: {relative_path}")
    return path.read_text(encoding="utf-8")


def parent_starter_sections(text: str) -> tuple[str, str]:
    diskusi_marker = "## 1. Parent Diskusi!"
    eksekusi_marker = "## 2. Parent Eksekusi!"
    if diskusi_marker not in text or eksekusi_marker not in text:
        raise AssertionError("Both canonical Parent starter sections must exist")
    diskusi = text.split(diskusi_marker, 1)[1].split(eksekusi_marker, 1)[0]
    eksekusi = text.split(eksekusi_marker, 1)[1]
    return diskusi, eksekusi


class MasterPromptContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.standard = read_repo_file("brain/operations/MASTER_PROMPT_STANDARD.md")
        cls.standard_lower = cls.standard.casefold()
        cls.starters = read_repo_file("brain/operations/CHAT_TRANSFER_PROMPTS.md")
        cls.diskusi, cls.eksekusi = parent_starter_sections(cls.starters)

    def test_canonical_standard_defines_the_required_compilation_contract(self):
        self.assertTrue((ROOT / "brain/operations/MASTER_PROMPT_STANDARD.md").is_file())
        required_concepts = (
            ("ordinary-language input", ("ordinary language", "automatically normalize")),
            ("role-aware compilation", ("role-aware master prompt",)),
            ("owner intent preservation", ("authoritative intent", "preserve")),
            ("no implied authorization", ("not a new authorization",)),
            ("exact scope", ("exact target paths", "permitted operations")),
            ("autonomous recovery", ("autonomous recovery", "exact-sha")),
            ("acceptance and evidence", ("acceptance and evidence",)),
            ("durable GitHub memory", ("github memory", "read-back verified")),
            ("safety and permission boundaries", ("safety", "permissions")),
        )
        for label, terms in required_concepts:
            with self.subTest(concept=label):
                for term in terms:
                    self.assertIn(term, self.standard_lower)

    def test_required_parent_entry_points_reference_the_canonical_standard(self):
        entry_points = (
            "AGENTS.md",
            "brain/maps/REPOSITORY_LOAD_MANIFEST.md",
            "brain/policy/MASTER_POLICY.md",
            "brain/policy/OPERATING_MODEL.md",
        )
        for relative_path in entry_points:
            with self.subTest(path=relative_path):
                self.assertIn("MASTER_PROMPT_STANDARD.md", read_repo_file(relative_path))

    def test_both_parent_starters_compile_ordinary_requests_internally(self):
        # The standard defines no-prefix ordinary input; each role starter must
        # compile ordinary owner messages internally and point to that standard.
        self.assertIn("special prefix", self.standard_lower)
        for role, block in (("Diskusi", self.diskusi), ("Eksekusi", self.eksekusi)):
            with self.subTest(role=role):
                lower = block.casefold()
                self.assertIn("ordinary", lower)
                self.assertIn("internally compile", lower)
                self.assertIn("brain/operations/master_prompt_standard.md", lower)
                self.assertIn("preserve", lower)

    def test_parent_starters_keep_distinct_parent_role_boundaries(self):
        diskusi = self.diskusi.casefold()
        eksekusi = self.eksekusi.casefold()
        self.assertIn("parent diskusi", diskusi)
        self.assertIn("do not execute child", diskusi)
        self.assertIn("prepare a ready package", diskusi)
        self.assertIn("parent eksekusi", eksekusi)
        self.assertTrue(
            "exact repository/path/phase/operation allowlist" in eksekusi
            or "exact repository/path/operation allowlist" in eksekusi
        )
        self.assertIn("exactly the current live ready parent package", eksekusi)
        self.assertIn("historic dec-brain-023", eksekusi)
        self.assertIn("not current authority", eksekusi)
        for child_lane in ("eksekusi code full!", "eksekusi build app!"):
            with self.subTest(child_lane=child_lane):
                self.assertNotIn(child_lane, diskusi)
                self.assertNotIn(child_lane, eksekusi)

    def test_parent_is_a_team_executor_while_children_remain_independent(self):
        policy = read_repo_file("brain/policy/MASTER_POLICY.md").casefold()
        operating_model = read_repo_file("brain/policy/OPERATING_MODEL.md").casefold()
        load_manifest = read_repo_file("brain/maps/REPOSITORY_LOAD_MANIFEST.md").casefold()
        architecture = read_repo_file(
            "docs/architecture/REPOSITORY_ARCHITECTURE_STANDARD.md"
        ).casefold()
        decision_log = read_repo_file(
            "brain/registries/decisions/DECISION_LOG.md"
        ).casefold()
        parent_team_sources = "\n".join(
            (policy, operating_model, load_manifest, architecture, decision_log)
        )
        self.assertIn("parent-as-team", parent_team_sources)
        self.assertIn("children remain independent", parent_team_sources)

        eksekusi = self.eksekusi.casefold()
        for capability in (
            "child code full",
            "child build app",
            "build",
            "qc",
            "artifact",
            "exact repository/path/operation allowlist",
        ):
            with self.subTest(capability=capability):
                self.assertIn(capability, eksekusi)

    def test_master_prompt_cannot_switch_lane_expand_scope_or_bypass_gates(self):
        for phrase in (
            "never silently switch",
            "does not change it",
            "scope expansion by implication",
            "safety",
            "permissions",
        ):
            with self.subTest(invariant=phrase):
                self.assertIn(phrase, self.standard_lower)


    def test_dec_brain_028_makes_blocked_a_recovery_signal_not_a_stop(self):
        for phrase in (
            "blocked", "diagnostic signal", "not a stop command",
            "root cause", "workflow/run/job/step", "smallest evidence-backed correction",
            "exact final source sha/tree", "continue through all downstream phases",
            "do not route routine failures back to diskusi",
            "no actionable in-scope repair",
        ):
            with self.subTest(requirement=phrase):
                self.assertIn(phrase, self.standard_lower)

    def test_recovery_scope_amendment_is_explicit_exact_and_fail_closed(self):
        for phrase in (
            "recovery-scope amendment", "exact repository", "exact path",
            "exact operation", "commit and read back the amendment first",
            "not implied wildcard access", "must not change the task objective",
            "trust or security model", "permission/secret/token change",
            "hardware", "physical operation", "irreversible external side effect",
            "hard task retry cap", "one-shot issue or workflow trigger",
        ):
            with self.subTest(requirement=phrase):
                self.assertIn(phrase, self.standard_lower)

    def test_parent_and_child_execution_lanes_do_not_hand_back_routine_failures(self):
        policy = read_repo_file("brain/policy/MASTER_POLICY.md").casefold()
        operating_model = read_repo_file("brain/policy/OPERATING_MODEL.md").casefold()
        chat_rules = read_repo_file("brain/policy/CHAT_RULES.md").casefold()
        agents = read_repo_file("AGENTS.md").casefold()
        decisions = read_repo_file("brain/registries/decisions/DECISION_LOG.md").casefold()
        combined = "\\n".join((policy, operating_model, chat_rules, agents, decisions))
        self.assertIn("dec-brain-028", combined)
        self.assertIn("do not route ordinary technical failures back to diskusi", combined)
        self.assertIn("parent diskusi remains planning-only", combined)
        self.assertIn("parent eksekusi", combined)

    def test_both_parent_starters_require_autonomous_recovery(self):
        self.assertIn("diagnose exact evidence", self.diskusi.casefold())
        self.assertIn("do not hand routine work back", self.diskusi.casefold())
        self.assertIn("blocked/failed/error/skipped/timeout", self.eksekusi.casefold())
        self.assertIn("never send routine failures to diskusi", self.eksekusi.casefold())
        self.assertIn("exact recovery-scope amendment", self.eksekusi.casefold())

    def test_one_prompt_must_close_or_explain_only_irreducible_external_dependency(self):
        self.assertIn("single owner prompt must be carried through", read_repo_file(
            "brain/registries/decisions/DECISION_LOG.md"
        ).casefold())
        self.assertIn("partial / blocked — external dependency", self.standard_lower)
        self.assertIn("one actionable resolver", self.standard_lower)

    def test_dec_brain_029_routes_family_wide_work_as_one_parent_team_package(self):
        decisions = read_repo_file("brain/registries/decisions/DECISION_LOG.md").casefold()
        standard = self.standard_lower
        operating_model = read_repo_file("brain/policy/OPERATING_MODEL.md").casefold()
        index = read_repo_file("brain/registries/projects/INDEX.md").casefold()

        self.assertIn("family-wide parent team work order", decisions)
        self.assertIn("one complete family-wide ready parent package", decisions)
        self.assertIn("no child repository is merged, replaced", decisions)
        self.assertIn("family-wide portfolio sweep", standard)
        self.assertIn("one coordinated ready parent package", standard)
        self.assertIn("does not merge or replace je, logos", standard)
        self.assertIn("family-wide portfolio work order", operating_model)
        self.assertIn("one ready parent package", operating_model)
        self.assertIn("not a repository merger or replacement", operating_model)
        self.assertIn("family-wide parent team takeover", index)
        self.assertIn("all actionable authorized workstreams", index)
        self.assertIn("remain independent", index)
        self.assertIn("family-wide", self.diskusi.casefold())
        self.assertIn("family-wide", self.eksekusi.casefold())
        self.assertIn("every named repository workstream", self.eksekusi.casefold())

    def test_dec_brain_031_uses_repository_scoped_agents_without_changing_chatgpt_topology(self):
        agent_prompt = read_repo_file("brain/operations/AI_AGENT_MASTER_PROMPT.md").casefold()
        agent_state = read_repo_file("brain/operations/AI_AGENT_SESSION_STATE.md").casefold()
        matrix = read_repo_file("brain/operations/AI_AGENT_REPOSITORY_MATRIX.md").casefold()
        policy = read_repo_file("brain/policy/MASTER_POLICY.md").casefold()
        operating_model = read_repo_file("brain/policy/OPERATING_MODEL.md").casefold()
        rules = read_repo_file("brain/policy/CHAT_RULES.md").casefold()
        agents = read_repo_file("AGENTS.md").casefold()

        self.assertIn("parent-only", agent_prompt)
        self.assertIn("an exact live ready parent package", agent_prompt)
        self.assertIn("no fixed 10-message cap", agent_prompt)
        self.assertIn("chat_created", agent_state)
        self.assertIn("not started", agent_state)
        self.assertIn("prompt_counter", agent_state)
        self.assertIn("active_mode", agent_state)
        self.assertIn("jexfyz-app", matrix)
        self.assertIn("je-cooler-x-newrepo", matrix)
        self.assertIn("logos-s10-app", matrix)
        self.assertIn("logos-frostlink-x-newrepo", matrix)
        self.assertIn("dec-brain-031", policy)
        self.assertIn("dec-brain-031", operating_model)
        self.assertIn("dec-brain-031", rules)
        self.assertIn("dec-brain-031", agents)
        self.assertIn("role-specific owner-message maximum per actual conversation", policy)
        self.assertIn("former family-wide agent topology", policy)
        self.assertIn("one independent ai agent conversation is bound to each actual git repository", operating_model)
        self.assertNotIn("default to one persistent chat for the whole connected brain/je/logos family", operating_model)
        self.assertNotIn("one persistent conversation with the canonical", rules)

    def test_ai_agent_prompt_state_matrix_and_inventory_paths_are_required(self):
        layout = read_repo_file("scripts/check_repository_layout.py")
        inventory = read_repo_file("brain/maps/REPOSITORY_UPGRADE_PLAN.md")
        for path in (
            "brain/operations/AI_AGENT_MASTER_PROMPT.md",
            "brain/operations/AI_AGENT_SESSION_STATE.md",
            "brain/operations/AI_AGENT_REPOSITORY_MATRIX.md",
        ):
            with self.subTest(path=path):
                self.assertIn(path, layout)
                self.assertIn(path, inventory)
    def test_dec_brain_032_applies_role_specific_chatgpt_prompt_budgets(self):
        policy = read_repo_file("brain/policy/MASTER_POLICY.md").casefold()
        decisions = read_repo_file("brain/registries/decisions/DECISION_LOG.md").casefold()
        operating_model = read_repo_file("brain/policy/OPERATING_MODEL.md").casefold()
        rules = read_repo_file("brain/policy/CHAT_RULES.md").casefold()
        agents = read_repo_file("AGENTS.md").casefold()
        agent_prompt = read_repo_file("brain/operations/AI_AGENT_MASTER_PROMPT.md").casefold()
        unified = read_repo_file("brain/operations/AI_AGENT_UNIFIED_MASTER_PROMPT.md").casefold()
        index = read_repo_file("brain/memory/MEMORY_INDEX.md").casefold()

        for path, text in (
            ("brain/policy/MASTER_POLICY.md", policy),
            ("brain/registries/decisions/DECISION_LOG.md", decisions),
            ("brain/policy/OPERATING_MODEL.md", operating_model),
            ("brain/policy/CHAT_RULES.md", rules),
            ("AGENTS.md", agents),
            ("brain/operations/MASTER_PROMPT_STANDARD.md", self.standard_lower),
        ):
            with self.subTest(path=path):
                self.assertIn("dec-brain-032", text)

        for role_row in (
            "| parent `diskusi!` | 10 |",
            "| child `diskusi!` (each registered child) | 10 |",
            "| parent `eksekusi!` | 5 |",
            "| child `eksekusi code full!` | 5 |",
            "| child `eksekusi build app!` | 5 |",
        ):
            with self.subTest(role_row=role_row):
                self.assertIn(role_row, decisions)

        diskusi, eksekusi = parent_starter_sections(self.starters)
        self.assertIn("counter: 1/10", diskusi.casefold())
        self.assertIn("prompt n/10", diskusi.casefold())
        self.assertIn("counter: 1/5", eksekusi.casefold())
        self.assertIn("4/5 = warning", eksekusi.casefold())
        self.assertIn("5/5 = limit reached", eksekusi.casefold())
        self.assertIn("prompt n/5", eksekusi.casefold())

        self.assertIn("no fixed 10-message cap", agent_prompt)
        self.assertIn("dec-brain-032", agent_prompt)
        self.assertIn("uncapped", agent_prompt)
        self.assertIn("dec-brain-032", unified)

        self.assertIn("never reset, truncated or borrowed", agents)
        self.assertIn("never reset, truncated or borrowed", policy)
        self.assertIn("n/5", operating_model)
        self.assertIn("dec-brain-032", index)

    def test_dec_brain_032_adoption_matrix_records_all_five_repositories(self):
        matrix = (ROOT / "brain/registries/projects/ADOPTION_MATRIX.md").read_text(encoding="utf-8")
        section = matrix.split("## DEC-BRAIN-032 role-specific ChatGPT prompt budget", 1)[1]

        for repository in (
            "TenzoNkz/Brain-Memory",
            "TenzoNkz/JEXFYZ-App",
            "TenzoNkz/JE-Cooler-X-NewRepo",
            "TenzoNkz/Logos-S10-App",
            "TenzoNkz/Logos-FrostLink-X-NewRepo",
        ):
            with self.subTest(repository=repository):
                self.assertIn(repository, section)

        for sha in (
            "e388ebbf8114e2c946f1f81b9261023fcf60eec9",
            "40a9fa2a333da0bea21509ea9eb109fa0d81f0d3",
            "551131494d97df1b9358506a576c785f599edf9a4068a9ab7c77d50c9e0b638b",
            "84c1c3f707645e38d3410547c1602e10cb331159",
            "5128e8032971380d27cb9f241665bcb85e8f605c8bf33c33dedaec5737f98b22",
        ):
            with self.subTest(sha=sha[:8]):
                self.assertIn(sha, section)

        self.assertEqual(5, section.count("truncated=false"))
        self.assertIn("| `Diskusi!` | 10 |", section)
        self.assertIn("| `Eksekusi Code Full!` | 5 |", section)
        self.assertIn("| `Eksekusi Build App!` | 5 |", section)
        self.assertIn("never reset, truncated or borrowed", matrix)
        self.assertNotIn("maximum-10 counter", matrix)

    def test_package_8_1_amendment_is_recorded_before_jexfyz_write(self):
        package = (ROOT / "brain/operations/PARENT_EXECUTION_PACKAGE.md").read_text(encoding="utf-8")
        self.assertIn("### 8.1 DEC-BRAIN-028 recovery-scope amendment", package)
        self.assertIn("brain/memory/PROJECT_STATE.md", package)
        self.assertIn("No wildcard and no further path.", package)


if __name__ == "__main__":
    unittest.main()
