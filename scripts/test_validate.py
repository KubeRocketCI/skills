"""Tests for the command patterns and the link check in validate.py.

Usage: python -m unittest discover -s scripts
"""

import tempfile
import unittest
from pathlib import Path

import validate


class MutatingTest(unittest.TestCase):
    def test_state_changing_commands_are_found(self):
        for line in [
            "kubectl delete pod x",
            "kubectl -n prod delete pod x",
            "kubectl --namespace prod rollout restart deploy/x",
            "kubectl --namespace=prod rollout undo deploy/x",
            "kubectl --context c -n prod scale deploy/x --replicas=0",
            "kubectl -n prod set image deploy/x app=img:1",
            "kubectl -n prod \\\n  delete pod x",
            "kubectl get pods && kubectl -n prod exec -it x -- sh",
            "krci pipelinerun start build-pipeline",
            "krci run start build-pipeline",
            "krci pipelinerun rerun build-orders-main-x7k2p",
            "krci -n team-b run rerun build-orders-main-x7k2p --param git-revision=main",
            "krci env deploy shop dev --version orders=main-20261221-095359",
            "krci -n team-b e deploy shop dev --version orders=1.0.0 --custom-values orders=true",
            "krci pipelinerun stop build-orders-main-x7k2p",
            "krci -n team-b run stop build-orders-main-x7k2p review-orders-main-a1b2c",
            "krci pipelinerun stop build-orders-main-x7k2p --dry-run",
            "krci project build orders --branch main",
            "krci proj build orders",
            "krci -o json project build orders",
            "krci branch create orders feature/login",
            "krci -n team-b branch create orders release/1.0 --from-commit main -o json",
            "krci --output json branch create orders feature/login --build-pipeline build-custom",
            "tkn pipeline start build",
            "tkn -n ns pipelinerun delete x",
            "helm -n prod upgrade app chart",
            "argocd app sync shop-prod-orders",
            "git push origin main",
            "gh pr merge 1",
            "gh pr create --fill",
            "gh release create v1.0.0",
            "gh workflow run release.yml",
            "glab mr merge 1",
        ]:
            with self.subTest(line=line):
                self.assertTrue(validate.find_mutating(line), line)

    def test_read_only_commands_are_not_found(self):
        for line in [
            "kubectl get pods -n prod",
            "kubectl -n prod describe pod x",
            "kubectl -n prod logs deploy/x --previous",
            "kubectl auth can-i delete pods -n prod",
            "kubectl get events --field-selector reason=Failed",
            "kubectl rollout status deploy/x",
            "kubectl rollout history deploy/x",
            "krci pipelinerun list --project orders --status failed --limit 1",
            "krci pipelinerun get build-orders-main-x7k2p --wait",
            "krci pipelinerun logs build-orders-main-x7k2p --task compile --step build --lines 50",
            "krci project build --help",
            "krci project build orders --branch main --dry-run -o yaml",
            "krci pipelinerun start build-pipeline --dry-run",
            "krci pipelinerun rerun build-orders-main-x7k2p --dry-run -o json",
            "krci pipelinerun rerun --help",
            "krci env deploy shop dev --version orders=1.0.0 --dry-run -o json",
            "krci env deploy --help",
            "kubectl -n prod delete pod x --dry-run=server",
            "krci project list -o json",
            "krci pipelinerun stop --help",
            "krci branch create --help",
            "krci branch create -h",
            "krci branch find feature/login -o json",
            "krci branch list orders --limit 5",
            "krci -n team-b branch get orders release/1.0 -o json",
            "krci env projects shop qa -o json",
            "tkn pipelinerun logs x",
            "helm -n prod history app",
            "argocd app get shop-prod-orders",
            "git log --oneline",
            "gh pr view 1",
            "gh release view v1.0.0",
        ]:
            with self.subTest(line=line):
                self.assertFalse(validate.find_mutating(line), line)


class SecretDumpTest(unittest.TestCase):
    def test_secret_dumps_are_found(self):
        for line in [
            "kubectl get secret s -o yaml",
            "kubectl -n ns get secrets -o json",
            "kubectl get secret s --output=json",
            "kubectl get secret s -o go-template='{{.data}}'",
            "kubectl get secret s -o template --template='{{.data}}'",
            "kubectl get secret s -o jsonpath='{.data.token}'",
            "kubectl view-secret s",
            "echo $X | base64 -d",
        ]:
            with self.subTest(line=line):
                self.assertTrue(validate.find_secret_dumps(line), line)

    def test_key_listing_is_allowed(self):
        for line in [
            "kubectl get secret s",
            "kubectl get secret s -o json | jq '.data | keys'",
            "kubectl describe secret s",
            "kubectl get secret s -o jsonpath='{.data.\\.dockerconfigjson}' | base64 -d | jq '.auths | keys'",
        ]:
            with self.subTest(line=line):
                self.assertFalse(validate.find_secret_dumps(line), line)


class ParseListTest(unittest.TestCase):
    def test_valid_values(self):
        self.assertEqual(validate.parse_list("dev, qa", validate.ROLE_VALUES), ({"dev", "qa"}, []))
        self.assertEqual(validate.parse_list("all", validate.ROLE_VALUES), ({"all"}, []))

    def test_invalid_values(self):
        for value in ["", "all, dev", "dev, tester", "dev, dev"]:
            with self.subTest(value=value):
                self.assertTrue(validate.parse_list(value, validate.ROLE_VALUES)[1], value)


class DescriptionTest(unittest.TestCase):
    WHEN = "Use when the developer types /krci-ask with a situation. Not for a story (`krci-trace-story`)."

    def test_description_with_trigger_passes(self):
        self.assertEqual(validate.description_problems("krci-ask", self.WHEN), [])

    def test_description_without_trigger_fails(self):
        problems = validate.description_problems("krci-ask", "Router for a situation.")
        self.assertEqual(problems, ["description must state triggers with 'Use when'"])

    def test_length_limits(self):
        long = "Use when " + "x" * validate.MAX_DESCRIPTION
        self.assertTrue(validate.description_problems("krci-ask", long))
        self.assertEqual(validate.description_problems(validate.ROUTER_SKILL, long), [])


class AnchorTest(unittest.TestCase):
    def test_heading_anchors(self):
        text = "# One `two`: three\n\n## Same\n\n## Same\n\n```bash\n# a comment\n```\n\n### [Link](x.md) text\n"
        self.assertEqual(validate.heading_anchors(text), {"one-two-three", "same", "same-1", "link-text"})

    def test_broken_anchors(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill = Path(tmp) / "SKILL.md"
            skill.write_text("# Skill\n\n## Wait for a run\n")
            page = Path(tmp) / "page.md"
            page.write_text("# Page\n")
            links = {
                "[a](SKILL.md#wait-for-a-run)": [],
                "[a](#page)": [],
                "[a](SKILL.md)": [],
                "[a](https://example.com/x.md#none)": [],
                "[a](missing.md#none)": [],
                "[a](SKILL.md#none)": ["SKILL.md#none"],
                "[a](#none)": ["#none"],
            }
            for text, want in links.items():
                with self.subTest(text):
                    self.assertEqual(validate.broken_anchors(page, text), want)


if __name__ == "__main__":
    unittest.main()
