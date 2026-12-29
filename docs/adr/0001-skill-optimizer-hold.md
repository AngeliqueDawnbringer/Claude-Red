# Skill optimizer publication and preview hold

The automatic external optimizer apply and preview workflows are intentionally removed. A public pull-request comment is not an approval to mutate source; optimizer execution and credential transfer also remain held until the external action's authority and data audience are independently established.

This change does not install a substitute optimizer, write or approve a pull request, change repository permissions, or add a new execution trigger. The existing independent source analysis workflow remains unchanged.

To exercise the offline control model from a checkout:

```sh
python3 -B -m unittest discover -s tests -p test_skill_writer_guard.py
```

The model tests the approval boundary and verifies that the two held workflows are absent. It does not authenticate a real provider request, reserve a real operation, or perform a write. The model's positive decision is not activation authorization.

A future apply implementation requires a separately reviewed, immutable proposal with exact repository, PR, head/base, allowed paths and artifact/patch digest; independently authenticated approval and current native evidence; durable one-use reservation; and a first-party non-force compare-and-swap limited to the authorized same-repository PR branch. Exact ref/tree readback is mandatory. Source edits, external actions or tokens, and approval/merge remain separate decisions.
